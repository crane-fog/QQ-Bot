import random

from plugins import Plugins, plugin_main
from src.Api import api
from src.event_handler.GroupMessageEventHandler import GroupMessageEvent
from src.PrintLog import Log


class Repeater(Plugins):
    """
    插件名：repeater \n
    插件类型：群聊插件 \n
    插件功能：当群聊有一定数量条复读消息时，bot会撤回最后一个复读消息并禁言该用户十分钟 \n
    """

    def __init__(self, bot):
        super().__init__(bot)
        self.name = "Repeater"
        self.type = "Group"
        self.author = "kiriko"
        self.introduction = """
                                人类的本质……
                                usage: auto
                            """
        self.init_status()
        self.message_latest = {}
        self.counts = {}

    @plugin_main(check_call_word=False)
    async def main(self, event: GroupMessageEvent, debug: bool):
        group_id = event.group_id
        threshold = self.config.get("threshold", 2)
        ban = self.config.get("ban", False)
        recall = self.config.get("recall", False)
        for_everyone = self.config.get("for_everyone", False)

        if not self.message_latest.get(group_id):
            self.message_latest[group_id] = ""

        # 对 CQ:image 里的 url 字段去掉以实现反复读
        resolved_message = self.clean_cq_image_url(event.message)

        message_newest = resolved_message
        if message_newest != self.message_latest[group_id]:
            self.message_latest[group_id] = message_newest
            self.counts[group_id] = 1
            return
        if message_newest.startswith("Theresa"):
            return

        if message_newest == self.message_latest[group_id]:
            self.counts[group_id] += 1

        # 到达阈值时正式进行插件的运行
        if self.counts[group_id] >= threshold:
            ignored_ids: list[int] = self.config.get("ignored_ids", [])
            reply_message = self.config.get("normal_message")
            card_cuts = event.card.split("-")
            ban_time = self.config.get("ban_time")
            ban_time_cuts = ban_time.split("-")
            min_ban_time = ban_time_cuts[0].split(":")
            max_ban_time = ban_time_cuts[1].split(":")
            duration = random.randint(
                int(min_ban_time[0]) * 3600 + int(min_ban_time[1]) * 60 + int(min_ban_time[2]),
                int(max_ban_time[0]) * 3600 + int(max_ban_time[1]) * 60 + int(max_ban_time[2]),
            )
            if len(card_cuts) == 3:
                if card_cuts[1] == "助教":
                    if for_everyone:
                        reply_message = self.config.get("special_message")
                    else:
                        return
            if event.user_id in ignored_ids:
                return
            if event.role in ["admin", "owner"]:
                api.groupService.send_group_msg(group_id=group_id, message=reply_message)
                return

            Log.debug(
                f"插件：{self.name}，用户{event.user_id}在群{group_id}复读了消息{message_newest}",
                debug,
            )

            if recall:
                api.groupService.delete_msg(message_id=event.message_id)

            if ban:
                api.groupService.set_group_ban(
                    group_id=group_id, user_id=event.user_id, duration=duration
                )

            api.groupService.send_group_msg(group_id=group_id, message=reply_message)
        return

    def clean_cq_image_url(self, text: str) -> str:
        idx = text.find("[CQ:image,")
        if idx == -1 or text.find(",url=", idx + 9) == -1:
            return text
        out = []
        pos = 0
        while idx != -1:
            end = text.find("]", idx + 10)
            if end == -1:
                break
            url_start = text.find(",url=", idx + 9, end)
            if url_start != -1:
                url_end = text.find(",", url_start + 5, end)
                out.append(text[pos:url_start])
                pos = end if url_end == -1 else url_end
            idx = text.find("[CQ:image,", end + 1)

        if pos == 0:
            return text
        out.append(text[pos:])
        return "".join(out)
