from plugins import Plugins, plugin_main
from src.Api import api
from src.event_handler.GroupMessageEventHandler import GroupMessageEvent


class TheresaHelp(Plugins):
    """
    插件名：TheresaHelp \n
    插件类型：群聊插件 \n
    插件功能：读取当前群聊启用了的插件，并将其self.introduction输出\n
    """

    def __init__(self, bot):
        super().__init__(bot)
        self.name = "TheresaHelp"
        self.type = "Group"
        self.author = "Heai"
        self.introduction = """
                                查看当前群聊启用的插件及说明，可选按插件名模糊查询
                                usage: Theresa help (<插件名>)
                            """
        self.init_status()

    @staticmethod
    def _format_plugin_intro(plugin) -> str:
        # 获取插件介绍，去除首尾空白
        intro = plugin.introduction.strip() if plugin.introduction else "暂无介绍"
        # 格式化输出，去除多余的缩进
        intro_lines = [line.strip() for line in intro.split("\n") if line.strip()]
        formatted_intro = "\n".join(intro_lines)
        return f"[{plugin.name}]\n{formatted_intro}"

    @plugin_main(call_word=["Theresa help"])
    async def main(self, event: GroupMessageEvent, debug: bool):
        group_id = event.group_id
        parts = event.message.split()
        # 搜索模式
        if len(parts) > 2:
            keyword = parts[2].lower()
            enabled_entries = []
            response = ""
            for plugin in self.bot.plugins_list:
                if group_id in plugin.effected_groups:
                    # 精确匹配 - 已启用
                    if plugin.name.lower() == keyword:
                        response = self._format_plugin_intro(plugin)
                        break
                    # 模糊匹配收集
                    if keyword in plugin.name.lower():
                        enabled_entries.append(self._format_plugin_intro(plugin))
                else:
                    # 精确匹配 - 未启用
                    if plugin.name.lower() == keyword:
                        response = f"插件 {plugin.name} 未在当前群聊启用"
                        break
            # 无精确匹配结果时
            if response == "":
                if enabled_entries:
                    response = "\n\n".join(enabled_entries)
                else:
                    response = f"未找到该群已启用的名称包含 {parts[2]} 的插件"
        # 全量模式
        else:
            response = "当前群聊启用的插件如下：\n\n"
            # 遍历所有已加载的插件
            for plugin in self.bot.plugins_list:
                # 如果当前群组在插件的启用列表中
                if group_id in plugin.effected_groups:
                    response += f"{self._format_plugin_intro(plugin)}\n\n"

        head = "()表示可选参数，<>表示替换内容\n\n"
        api.groupService.send_group_msg(group_id=group_id, message=head + response.strip())
