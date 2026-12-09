"""Lightweight, zero-image-token MCP server for huangdou-meme stickers."""
import base64
import json
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = ROOT / "assets" / "index.json"
STICKER_DIR = ROOT / "assets" / "sticker"
THUMB_DIR = ROOT / "assets" / "thumb"

URI = "ui://huangdou-meme/panel.html"
MIME = "text/html;profile=mcp-app"


def load_index():
    """Load the sticker metadata index."""
    return json.loads(INDEX_PATH.read_text("utf-8"))


def make_tool(name, description, fields=(), required=(), meta=None):
    """Build an MCP tool definition."""
    schema = {
        "type": "object",
        "properties": {f: {"type": "string"} for f in fields},
        "required": list(required),
        "additionalProperties": False,
    }
    res = {"name": name, "description": description, "inputSchema": schema}
    if meta:
        res["_meta"] = meta
    return res


UI_ONLY = {"ui": {"visibility": ["app"]}}
TOOLS = [
    make_tool(
        "library",
        "打开 😏 黄豆表情图库面板。",
        meta={
            "ui": {"resourceUri": URI},
            "com.google.antigravity/ui": {
                "entrypoints": [{"type": "aux_pane", "title": "😏 黄豆表情图库"}]
            },
        },
    ),
    make_tool("search", "按名称、分类或关键词搜索黄豆表情，返回暗号和含义（0图片Token）。", ["query"]),
    make_tool("get_sticker", "获取指定黄豆表情的含义、暗号和可直接回复的 Markdown。", ["name"], ["name"]),
    make_tool("list_ui", "图库面板列表", meta=UI_ONLY),
    make_tool("thumbnail", "获取图库面板缩略图", ["name"], ["name"], UI_ONLY),
]


def file_uri(path: Path) -> str:
    """Convert a local file path to a properly encoded file:// URI."""
    return "file://" + urllib.parse.quote(str(path.resolve()))


def invoke(name, args):
    """Execute an MCP tool call."""
    items = load_index()
    if name == "library":
        return {"message": "已打开 😏 黄豆表情图库。"}

    if name == "search":
        q = args.get("query", "").strip().casefold()
        matched = [
            {
                "name": s["name"],
                "category": s["category"],
                "keywords": s["keywords"],
                "token": f":{s['name']}:",
            }
            for s in items
            if q in (s["name"] + s["category"] + s["keywords"]).casefold()
        ]
        return {"stickers": matched[:25], "total": len(matched)}

    if name == "list_ui":
        return {
            "stickers": [
                {
                    "name": s["name"],
                    "category": s["category"],
                    "keywords": s["keywords"],
                    "token": f":{s['name']}:",
                    "animated": s.get("animated", False),
                }
                for s in items
            ]
        }

    if name == "get_sticker":
        target = args["name"].strip().strip(":")
        hit = next((s for s in items if s["name"] == target), None)
        if not hit:
            hit = next((s for s in items if target.casefold() in s["name"].casefold()), None)
        if hit:
            uri = file_uri(STICKER_DIR / hit["file"])
            return {
                "name": hit["name"],
                "category": hit["category"],
                "keywords": hit["keywords"],
                "token": f":{hit['name']}:",
                "reply": f"![meme]({uri})",
            }
        raise ValueError(f"未找到表情：{target}")

    if name == "thumbnail":
        target = args["name"].strip().strip(":")
        for s in items:
            if s["name"] == target:
                thumb_file = s.get("thumb", s["file"])
                data = (THUMB_DIR / thumb_file).read_bytes()
                b64 = base64.b64encode(data).decode("ascii")
                return {"url": f"data:image/png;base64,{b64}"}
        raise ValueError(f"未找到缩略图：{target}")

    raise ValueError(f"未知工具：{name}")


def dispatch(req):
    """Dispatch a JSON-RPC request."""
    method = req["method"]
    params = req.get("params", {})
    if method == "initialize":
        versions = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
        v = params.get("protocolVersion")
        return {
            "protocolVersion": v if v in versions else versions[0],
            "capabilities": {"tools": {}, "resources": {}},
            "serverInfo": {"name": "huangdou-meme", "version": "1.0.0"},
        }
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": TOOLS}
    if method == "resources/list":
        return {"resources": [{"uri": URI, "name": "😏 黄豆表情图库", "mimeType": MIME}]}
    if method == "resources/templates/list":
        return {"resourceTemplates": []}
    if method == "resources/read" and params.get("uri") == URI:
        html = (ROOT / "scripts" / "panel.html").read_text("utf-8")
        return {"contents": [{"uri": URI, "mimeType": MIME, "text": html}]}
    if method == "tools/call":
        try:
            data = invoke(params["name"], params.get("arguments", {}))
            summary = data.get("message") or (
                "已加载" if "url" in data else json.dumps(data, ensure_ascii=False)
            )
            return {"content": [{"type": "text", "text": summary}], "structuredContent": data}
        except Exception as exc:
            return {"isError": True, "content": [{"type": "text", "text": str(exc)}]}
    raise KeyError(method)


if __name__ == "__main__":
    for line in sys.stdin:
        req = {}
        try:
            req = json.loads(line)
            if "id" not in req:
                continue
            reply = {"result": dispatch(req)}
        except KeyError as exc:
            reply = {"error": {"code": -32601, "message": str(exc)}}
        except Exception as exc:
            reply = {"error": {"code": -32603, "message": str(exc)}}
        print(json.dumps({"jsonrpc": "2.0", "id": req.get("id"), **reply}, ensure_ascii=False), flush=True)
