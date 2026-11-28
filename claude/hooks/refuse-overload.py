#!/usr/bin/env python3
"""PreToolUse hook: refuse a Bash command that would overload the machine.

It knows the plain spellings of three: `yes` with nothing reading it, `stress` and `stress-ng`,
and a `find` of the whole disk. A busy loop written out, or a command inside `bash -c` or a
here-document, passes. A command it cannot parse passes too.
"""
import json, os, re, shlex, sys

PUNCTUATION = "();<>|&\n"
KEYWORDS = {"do", "then", "else", "elif", "if", "while", "until", "!", "{", "time"}
WRAPPERS = {"timeout", "gtimeout", "nice", "nohup", "setsid", "sudo", "env", "exec", "command", "taskpolicy", "caffeinate"}
HEREDOC = re.compile(r"(?<!<)<<(-?)[ \t]*(['\"]?)(\w+)\2(?!<)")


def without_heredocs(command):
    kept, pending = [], []
    for line in command.split("\n"):
        if pending:
            dash, end = pending[0]
            if (line.lstrip("\t") if dash else line) == end:
                pending.pop(0)
            continue
        kept.append(line)
        pending = [(m[1], m[3]) for m in HEREDOC.finditer(line)]
    return "\n".join(kept)


def commands(command):
    """Yield each simple command's words, the punctuation after it and how many parentheses are open."""
    lexer = shlex.shlex(without_heredocs(command).replace("\\\n", " "), posix=True, punctuation_chars=PUNCTUATION)
    lexer.whitespace, lexer.whitespace_split, lexer.commenters = " \t", True, ""
    words, depth = [], 0
    for token in [*lexer, "\n"]:
        if set(token) <= set(PUNCTUATION) and not set(token) & set("<>"):
            yield words, token, depth
            words, depth = [], max(0, depth + token.count("(") - token.count(")"))
        else:
            words.append(token)


def bare(words):
    """Drop what may stand before a command's own name: keywords, assignments, wrappers and their options."""
    words, wrapped = list(words), False
    while words:
        name = os.path.basename(words[0])
        if name in WRAPPERS:
            wrapped = True
        elif not (name in KEYWORDS or re.match(r"\w+=", words[0]) or wrapped and re.match(r"-|[\d.]+[smhd]?$", words[0])):
            break
        words.pop(0)
    return words


def searches_whole_disk(args):
    if "-maxdepth" in args:
        return False
    for arg in args:
        if arg in ("-H", "-L", "-P", "-E", "-X", "-x", "-s"):
            continue
        if arg.startswith("-"):
            return False
        if arg.strip("/") == "":
            return arg != ""
    return False


def refusal(command):
    for words, after, depth in commands(command):
        words = bare(words)
        if not words:
            continue
        name = os.path.basename(words[0])
        piped = after.startswith("|") and not after.startswith("||")
        case_pattern = len(words) == 1 and after.startswith(")") and depth == 0
        if name == "yes" and not piped and not case_pattern or name in ("stress", "stress-ng"):
            return f"`{name}` only burns CPU on a machine the user and other agents share. To test slowness, throttle inside one browser (CDP Emulation.setCPUThrottlingRate) or test the timing directly."
        if name in ("find", "bfs") and searches_whole_disk(words[1:]):
            return "Searching the whole disk loads a machine the user and other agents share. Name the directories the file can be in, or add -maxdepth."
    return None


event = json.load(sys.stdin)
try:
    reason = refusal(event["tool_input"]["command"])
except ValueError:  # unbalanced quotes
    reason = None
if reason:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": reason}}))
