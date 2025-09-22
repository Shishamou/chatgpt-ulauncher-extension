from ulauncher.api.client.Extension import Extension
from ulauncher.api.client.EventListener import EventListener
from ulauncher.api.shared.event import KeywordQueryEvent
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.action.RunScriptAction import RunScriptAction
import urllib.parse
import shlex

class ChatGptTerminal(Extension):
    def __init__(self):
        super().__init__()
        self.subscribe(KeywordQueryEvent, KeywordQueryEventListener())

def get_open_browser_command(question = '', is_temporary = False) -> str:
    base_url = "https://chatgpt.com"
    question = (question or "").strip()

    params = []
    if is_temporary:
        params.append(("temporary-chat", "true"))
    if question:
        params.append(("q", question))

    url = base_url
    if params:
        query = urllib.parse.urlencode(params, safe="")
        url = f"{base_url}?{query}"

    safe_url = shlex.quote(url)
    return f"xdg-open {safe_url}"

class KeywordQueryEventListener(EventListener):
    def on_event(self, event, extension):
        argument = event.get_argument() or ''
        input_keyword = event.get_keyword() or ''

        kw_normal = extension.preferences.get('kw_normal') or 'c'
        kw_temporary = extension.preferences.get('kw_temporary') or 'ct'

        if input_keyword == kw_temporary:
            cmd = get_open_browser_command(argument, True)

            if argument:
                resultLabel = f'Ask ChatGPT "{argument}"'
            else:
                resultLabel = 'Open ChatGPT (Temporary Chat)'

            return RenderResultListAction([
                ExtensionResultItem(
                    icon='images/icon.png',
                    name=resultLabel,
                    description='Open a new ChatGPT temporary conversation in the browser',
                    on_enter=RunScriptAction(cmd, [])
                )
            ])

        else:
            cmd = get_open_browser_command(argument)

            if argument:
                resultLabel = f'Ask ChatGPT "{argument}"'
            else:
                resultLabel = 'Open ChatGPT'

            return RenderResultListAction([
                ExtensionResultItem(
                    icon='images/icon.png',
                    name=resultLabel,
                    description='Open a new ChatGPT conversation in the browser',
                    on_enter=RunScriptAction(cmd, [])
                )
            ])

if __name__ == '__main__':
    ChatGptTerminal().run()
