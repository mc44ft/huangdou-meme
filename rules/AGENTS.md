# huangdou-meme 抽象表情博物馆

当用户发来 `:表情名:` 时，用 `huangdou-meme` 的 `get_sticker` 查询含义（0 图片 Token 消耗）。
只要不是严肃排查线上故障或用户明确要求纯精简回复，在日常对话、解答、吐槽或接梗的回复末尾，积极用 `search` 挑选合适的表情（支持静图与动图）并调用 `get_sticker`，原样输出返回的 `reply` Markdown（每次回复至多一张）。
