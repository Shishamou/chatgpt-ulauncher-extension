from ulauncher.api.client.Extension import Extension
from ulauncher.api.client.EventListener import EventListener
from ulauncher.api.shared.event import KeywordQueryEvent
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.action.RunScriptAction import RunScriptAction
import urllib.parse

class ChatGptTerminal(Extension):
    def __init__(self):
        super().__init__()
        self.subscribe(KeywordQueryEvent, KeywordQueryEventListener())

def get_open_browser_command(argument=''):
    if argument:
        encoded_arg = urllib.parse.quote(argument)
        return f'xdg-open https://chatgpt.com?q={encoded_arg}'
    else:
        return 'xdg-open https://chatgpt.com'

class KeywordQueryEventListener(EventListener):
    def on_event(self, event, extension):
        argument = event.get_argument() or '';

        if argument:
            resultLabel = f'Ask ChatGPT "{argument}"';
        else:
            resultLabel = 'Open ChatGPT';
 
        cmd = get_open_browser_command(argument)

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
