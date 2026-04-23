import re
import sys

class Formatter:
    def __init__(self, cmd):
        self.width_even = 75
        self.width_odd = 75
        self.hyphen = False
        self._parse_cmd(cmd)

    def _parse_cmd(self, cmd):
        args = cmd.split()
        if "h" in args:
            self.hyphen = True
        if "-w-e" in args:
            idx = args.index("-w-e")
            if idx + 1 < len(args) and args[idx + 1].isdigit():
                self.width_even = int(args[idx + 1])
        if "-w-o" in args:
            idx = args.index("-w-o")
            if idx + 1 < len(args) and args[idx + 1].isdigit():
                self.width_odd = int(args[idx + 1])
        if "-w" in args:
            idx = args.index("-w")
            if idx + 1 < len(args) and args[idx + 1].isdigit():
                self.width_even = self.width_odd = int(args[idx + 1])

    def _is_link_or_email(self, word):
        return "@" in word or word.startswith(("http://", "https://"))

    def _is_list_marker(self, word):
        return re.match(r"^(\*|-|\d+\.|\d+\))$", word)

    def _split_tokens(self, text):
        text = " ".join(text.split())
        out = []
        pattern = re.compile(r"^(\*|-|\d+\.|\d+\))([A-Za-z].*)$")
        for word in text.split():
            match = pattern.match(word)
            if match:
                out.extend([match.group(1), match.group(2)])
            else:
                out.append(word)
        return out

    def format(self, content):
        paras = [p.strip() for p in content.split("\n\n") if p.strip()]
        result = []
        line_idx = 0

        for para in paras:
            words = self._split_tokens(para)
            i = 0
            current = ""
            while i < len(words):
                word = words[i]
                limit = self.width_even if line_idx % 2 == 0 else self.width_odd

                if self._is_list_marker(word) and current:
                    result.append(current)
                    line_idx += 1
                    current = ""

                prefix = " " if current else ""

                if self._is_list_marker(word):
                    current = word
                    i += 1
                    continue

                if len(current) + len(prefix) + len(word) <= limit:
                    current += prefix + word
                    i += 1
                else:
                    if self._is_link_or_email(word):
                        if not current:
                            current = word
                            i += 1
                        else:
                            result.append(current)
                            line_idx += 1
                            current = ""
                    elif self.hyphen:
                        room = limit - len(current) - (1 if current else 0) - 1
                        if room > 0:
                            piece = word[:room]
                            current += prefix + piece + "-"
                            words[i] = word[room:]
                            result.append(current)
                            line_idx += 1
                            current = ""
                        else:
                            result.append(current)
                            line_idx += 1
                            current = ""
                    else:
                        result.append(current)
                        line_idx += 1
                        current = ""

            if current:
                result.append(current)
                line_idx += 1

        return "\n".join(result)

def solve():
    try:
        n = int(sys.stdin.readline().strip())
    except:
        n = 0

    data = [sys.stdin.readline().rstrip("\n") for _ in range(n)]
    cmd = sys.stdin.readline().strip()
    text = "\n".join(data)

    if not cmd:
        return

    fmt = Formatter(cmd)
    print(fmt.format(text), end="")

solve()
