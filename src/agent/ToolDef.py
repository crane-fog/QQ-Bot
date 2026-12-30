from collections.abc import Callable
from typing import Literal, TypedDict

from openai.types.chat import ChatCompletionToolUnionParam

import src.agent.Tools as Tool
from src.Api import api


class ToolDef(TypedDict):
    func: Callable
    type: Literal["default", "async", "image", "restricted", "deepseek_remote_tool"]
    declaration: ChatCompletionToolUnionParam


tool_defs: list[ToolDef] = [
    {
        "func": api.asyncPrivateService.send_private_msg,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "send_private_msg",
                "strict": False,
                "description": "Send a private message to a user.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {
                            "type": "integer",
                            "description": "The user ID of the recipient.",
                        },
                        "message": {
                            "type": "string",
                            "description": "The message content to send.",
                        },
                    },
                    "required": ["user_id", "message"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.send_group_msg,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "send_group_msg",
                "strict": False,
                "description": "Send a message to a group. Be aware that your output will always be sent to the current group by default, so you should only use this tool when you have to send multiple messages to the current group. You shouldn't send messages to other groups unless necessary.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "group_id": {
                            "type": "integer",
                            "description": "The group ID to send the message to.",
                        },
                        "message": {"type": "string", "description": "The message to send."},
                    },
                    "required": ["group_id", "message"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.get_group_member_list,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "get_group_member_list",
                "strict": False,
                "description": "Get the list of members in a group. Be careful when using this tool, as it may return a large amount of data.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "group_id": {
                            "type": "integer",
                            "description": "The group ID to retrieve members from.",
                        },
                        "no_cache": {
                            "type": "boolean",
                            "description": "Whether to bypass the cache and fetch fresh data. Defaults to true.",
                        },
                    },
                    "required": ["group_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.get_group_member_info,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "get_group_member_info",
                "strict": False,
                "description": "Get information about a specific member in a group.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "group_id": {
                            "type": "integer",
                            "description": "The group ID where the member is located.",
                        },
                        "user_id": {
                            "type": "integer",
                            "description": "The user ID of the member to retrieve information for.",
                        },
                        "no_cache": {
                            "type": "boolean",
                            "description": "Whether to bypass the cache and fetch fresh data. Defaults to true.",
                        },
                    },
                    "required": ["group_id", "user_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.set_group_ban,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "set_group_ban",
                "strict": False,
                "description": "Ban a user in a group, the user will not be able to send messages in the group for a certain period of time. You can unset the ban by use duration 0. You should prudently use this tool.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {
                            "type": "integer",
                            "description": "The user ID of the person to ban.",
                        },
                        "group_id": {
                            "type": "integer",
                            "description": "The group ID where the ban will be applied.",
                        },
                        "duration": {
                            "type": "integer",
                            "description": "The duration of the ban in seconds. Must be in the range of 0 to 2592000.",
                        },
                    },
                    "required": ["user_id", "group_id", "duration"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.set_group_kick,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "set_group_kick",
                "strict": False,
                "description": "Kick a user from a group. You should prudently use this tool. Use this tool may cause serious consequences. ONLY USE THIS TOOL WHEN ADMINISTRATORS OR YOUR OWNER REQUESTS YOU TO DO SO.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "group_id": {
                            "type": "integer",
                            "description": "The group ID where the kick will be applied.",
                        },
                        "user_id": {
                            "type": "integer",
                            "description": "The user ID of the person to kick.",
                        },
                    },
                    "required": ["group_id", "user_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.delete_msg,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "delete_msg",
                "strict": False,
                "description": "Delete / Recall a group message by its ID. The message will be deleted for all users in the group. You should prudently use this tool.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "message_id": {
                            "type": "integer",
                            "description": "The ID of the message to delete.",
                        }
                    },
                    "required": ["message_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.get_group_info,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "get_group_info",
                "strict": False,
                "description": "Get information about a specific group.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "group_id": {
                            "type": "integer",
                            "description": "The group ID to retrieve information for.",
                        }
                    },
                    "required": ["group_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.set_msg_emoji_like,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "set_msg_emoji_like",
                "strict": False,
                "description": "Like an emoji on a message.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "message_id": {
                            "type": "integer",
                            "description": "The ID of the message to like.",
                        },
                        "emoji_id": {
                            "type": "string",
                            "description": "The ID of the emoji to like.",
                        },
                    },
                    "required": ["message_id", "emoji_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncGroupService.send_group_poke,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "send_group_poke",
                "strict": False,
                "description": "Send a poke to a user in a group.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "group_id": {
                            "type": "integer",
                            "description": "The group ID where the poke will be sent.",
                        },
                        "user_id": {
                            "type": "integer",
                            "description": "The user ID of the person to poke.",
                        },
                    },
                    "required": ["group_id", "user_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": api.asyncMessageService.get_msg,
        "type": "async",
        "declaration": {
            "type": "function",
            "function": {
                "name": "get_msg",
                "strict": False,
                "description": "Get the content of a message by its ID.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "message_id": {
                            "type": "integer",
                            "description": "The ID of the message to retrieve.",
                        }
                    },
                    "required": ["message_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": Tool.restricted_shell,
        "type": "restricted",
        "declaration": {
            "type": "function",
            "function": {
                "name": "shell",
                "strict": False,
                "description": "Execute a shell command on the server. This tool is restricted to the owner of the bot. You should prudently use this tool.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "cmd": {"type": "string", "description": "The shell command to execute."}
                    },
                    "required": ["cmd"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": Tool.read_img_file,
        "type": "image",
        "declaration": {
            "type": "function",
            "function": {
                "name": "read_img_file",
                "strict": False,
                "description": "Read an image file with its full path or URL. You must provide one of the two parameters.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "path": {
                            "type": "string",
                            "description": "The path of the image file to read.",
                        },
                        "url": {"type": "string", "description": "The URL of the image to read."},
                    },
                    "required": [],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": Tool.web_search,
        "type": "deepseek_remote_tool",
        "declaration": {
            "type": "function",
            "function": {
                "name": "web_search",
                "strict": False,
                "description": "搜索网页或图片，返回结构化的结果列表。支持文本搜索与图片搜索。结果条目部分字段解释：rerank_score = 排序分数，0～3 分，综合考虑相关性、权威性、时效性等维度，大于等于 1.5 分为优质结果。url = 搜索结果链接；图片搜索时为图片所在来源页的链接。date = 发布时间，统一为东八区的 RFC 3339 格式（+08:00）。authority = 网页权威性，0～4（-1 表示未知）；大于等于 3 为极权威结果。",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "type": {
                            "type": "string",
                            "description": "搜索类型：text 为文本搜索，text_to_image 为以文搜图，image_to_image 为以图搜图。默认为 text。",
                        },
                        "query": {
                            "type": "string",
                            "description": "搜索词。text 与 text_to_image 必填，image_to_image 可选（作为辅助检索文本）。必须为 1～10000 个 Unicode 字符，且不能全为空白。text 支持 site:、-site:、引号等搜索语法。",
                        },
                        "image": {
                            "type": "object",
                            "description": "image_to_image 的查询图片。type 为 image_to_image 时必填，其它类型不接受该字段。url 与 path 必须且只能传一个，region 选填。",
                            "properties": {
                                "url": {
                                    "type": "string",
                                    "description": "查询图片地址。不超过 8192 个字符，必须为含 host 的 HTTP/HTTPS URL，且不能携带用户名或密码。",
                                },
                                # 此处原始 API 为 base64，为适应 CQ image 的获取，由模型传入本地路径，工具代码将实际以 base64 发送 API 请求
                                "path": {
                                    "type": "string",
                                    "description": "查询图片的完整本地路径。",
                                },
                                "region": {
                                    "type": "object",
                                    "description": "查询图片中参与搜索的区域，使用相对坐标，取值 0～1。默认使用整张图片；设置后只使用裁剪出的区域。要求 x_max > x_min、y_max > y_min。",
                                    "properties": {
                                        "x_min": {
                                            "type": "number",
                                            "description": "区域左边界，默认为 0。",
                                        },
                                        "y_min": {
                                            "type": "number",
                                            "description": "区域上边界，默认为 0。",
                                        },
                                        "x_max": {
                                            "type": "number",
                                            "description": "区域右边界，默认为 1。",
                                        },
                                        "y_max": {
                                            "type": "number",
                                            "description": "区域下边界，默认为 1。",
                                        },
                                    },
                                },
                            },
                        },
                        "count": {
                            "type": "integer",
                            "description": "返回条数，取值在 1 到 50 之间，默认为 10。",
                        },
                        "ori_question": {
                            "type": "string",
                            "description": "触发搜索的用户原始问题，1～10000 个字符。提供该字段有助于更好地理解搜索意图；不传入视为未提供。",
                        },
                        "need_content": {
                            "type": "boolean",
                            "description": "是否在 content 中返回网页正文。默认为 false。无论该参数为何，对于每个返回条目，文本搜索总将提供摘要，图片搜索总将提供摘要与该网页上最匹配的一张图片",
                        },
                    },
                    "required": [],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": Tool.web_fetch,
        "type": "deepseek_remote_tool",
        "declaration": {
            "type": "function",
            "function": {
                "name": "web_fetch",
                "strict": False,
                "description": "抓取网页，返回页面标题与 Markdown 格式的内容。",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "url": {
                            "type": "string",
                            "description": "要抓取的网页地址，长度不超过 8192；必须为含 host 的 HTTP/HTTPS URL，且不能携带用户名或密码。",
                        }
                    },
                    "required": ["url"],
                    "additionalProperties": False,
                },
            },
        },
    },
    {
        "func": Tool.set_notification,
        "type": "default",
        "declaration": {
            "type": "function",
            "function": {
                "name": "set_notification",
                "strict": False,
                "description": "Set a notification message to be sent after a specified wait time. You should use [CQ:at,qq=123456] to mention specific users in the notification message. Be aware that the message will be later sent by yourself, so you should keep your persona.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "wait_time": {
                            "type": "integer",
                            "description": "The time in seconds to wait before sending the notification.",
                        },
                        "msg": {
                            "type": "string",
                            "description": "The notification message to send.",
                        },
                        "group_id": {
                            "type": "integer",
                            "description": "The group ID where the notification will be sent.",
                        },
                    },
                    "required": ["wait_time", "msg", "group_id"],
                    "additionalProperties": False,
                },
            },
        },
    },
]
