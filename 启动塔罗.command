#!/bin/zsh
cd "$(dirname "$0")" || exit 1

PORT=8766
URL="http://localhost:${PORT}/app/index.html"

if /usr/bin/curl -fsS "$URL" >/dev/null 2>&1; then
  echo "塔罗本地服务已经在运行。"
  /usr/bin/open "$URL"
  echo "已打开：$URL"
  echo "可以关闭这个窗口。"
  exit 0
fi

echo "正在启动塔罗本地服务..."
echo "打开地址：$URL"
echo ""
echo "直播使用期间请保持这个窗口打开。结束后关闭窗口即可停止服务。"
echo ""

/usr/bin/open "$URL"
/usr/bin/python3 -m http.server "$PORT" --bind 127.0.0.1
