import os
import re
import time

from jinja2 import Template

from plugins import Plugins, plugin_main
from src.agent.AIService import ai
from src.Api import api
from src.event_handler.GroupMessageEventHandler import GroupMessageEvent
from src.PrintLog import Log
from utils.CQType import At, Reply


class TheresaTrans(Plugins):
    """
    插件名：TheresaTrans \n
    插件类型：群聊插件 \n
    插件功能：将群聊消息在中文和英文之间互译\n
    """

    def __init__(self, bot):
        super().__init__(bot)
        self.name = "TheresaTrans"
        self.type = "Group"
        self.author = "Yinfelix"
        self.introduction = """
                                将消息在中文和英文之间互译
                                usage: Theresa translate/trans <文本>
                            """
        self.init_status()

        self.user_cooldown = {}
        self.cooldown_time = 1

        with open(os.path.join(os.path.dirname(__file__), "prompt.j2"), encoding="utf-8") as f:
            self.persona_template = Template(f.read())

    @plugin_main(call_word=["Theresa translate", "Theresa trans"])
    async def main(self, event: GroupMessageEvent, debug: bool):
        message = event.message

        command = next(
            (word for word in ("Theresa translate", "Theresa trans") if message.startswith(word)),
            None,
        )
        if command is None:
            return

        translation = re.sub(r"\[.*?\]", "", message[len(command) :]).strip()
        if not translation:
            await api.asyncGroupService.send_group_msg(
                group_id=event.group_id, message="请输入要翻译的内容哦"
            )
            return

        current_time = time.time()
        last_translation_time = self.user_cooldown.get(event.user_id, 0)

        if current_time - last_translation_time < self.cooldown_time:
            remaining = self.cooldown_time - int(current_time - last_translation_time)
            await api.asyncGroupService.send_group_msg(
                group_id=event.group_id,
                message=f"{At(qq=event.user_id)} 请求太快啦，请等待{remaining}秒后再试哦~",
            )
            return

        try:
            self.user_cooldown[event.user_id] = current_time
            await api.asyncGroupService.send_group_msg(
                group_id=event.group_id, message="小特正在翻译中~"
            )

            response = await ai.generate(
                "Theresa_simple",
                [
                    {"role": "system", "content": self.persona_template.render()},
                    {"role": "user", "content": translation},
                ],
            )

            reply_message = Reply(id=event.message_id) + response
            await api.asyncGroupService.send_group_msg(
                group_id=event.group_id, message=reply_message
            )

            Log.debug(f"插件：{self.name}运行正确，成功翻译用户{event.user_id}的消息", debug)

        except Exception as e:
            Log.error(f"插件：{self.name}运行时出错：{e}")
            await api.asyncGroupService.send_group_msg(
                group_id=event.group_id,
                message=f"{At(qq=event.user_id)} 处理请求时出错了: {str(e)}",
            )
