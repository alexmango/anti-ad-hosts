
import urllib.request
from pathlib import Path

SOURCE_URL = (
    "https://raw.githubusercontent.com/"
    "privacy-protection-tools/anti-AD/master/anti-ad-domains.txt"
)

OUTPUT_FILE = Path("hosts.txt")


def main():
    request = urllib.request.Request(
        SOURCE_URL,
        headers={"User-Agent": "anti-AD-hosts-updater"}
    )

    with urllib.request.urlopen(request, timeout=60) as response:
        content = response.read().decode("utf-8-sig")

    output = []

    for line in content.splitlines():
        stripped = line.strip()

        # 空行保持原样
        if not stripped:
            output.append(line)
            continue

        # 注释行不添加前缀
        if stripped.startswith("#"):
            output.append(line)
            continue

        # 普通域名添加 0.0.0.0
        output.append(f"0.0.0.0 {stripped}")

    result = "\n".join(output) + "\n"

    OUTPUT_FILE.write_text(result, encoding="utf-8")

    print(f"转换完成，共处理 {len(output)} 行")
    print(f"输出文件大小：{OUTPUT_FILE.stat().st_size} bytes")


if __name__ == "__main__":
    main()
