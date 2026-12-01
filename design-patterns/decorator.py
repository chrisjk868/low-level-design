# Example of a decorator

from abc import ABC, abstractmethod

# Component Interface
class TextView(ABC):
    @abstractmethod
    def render(self, text: str):
        raise NotImplementedError
    
# Concrete component
class PlainTextView(TextView):
    def render(self, text: str):
        return f'Original Text: {text}'

# Abstract Decorator ~ keeps reference to concrete component
# Implements component interface
# Adds functionality on top of target wrapped function from concrete component
class TextDecorator(TextView):
    def __init__(self, inner_text_view: TextView):
        self._inner_text_view = inner_text_view

# Concrete Decorators
class BoldDecorator(TextDecorator):
    def __init__(self, inner_text_view: TextView):
        super().__init__(inner_text_view)

    def render(self, text):
        return f"<b>{self._inner_text_view.render(text)}</b>"

class ItalicDecorator(TextDecorator):
    def __init__(self, inner_text_view: TextView):
        super().__init__(inner_text_view)

    def render(self, text):
        return f"<i>{self._inner_text_view.render(text)}</i>"

class UnderlineDecorator(TextDecorator):
    def __init__(self, inner_text_view: TextView):
        super().__init__(inner_text_view)

    def render(self, text):
        return f"<u>{self._inner_text_view.render(text)}</u>"

if __name__ == '__main__':
    # Concrete Component
    plain_text_view = PlainTextView()
    print(plain_text_view.render('TEST'))

    # Decorators
    bold = BoldDecorator(plain_text_view)
    print(bold.render('TEST'))

    italic = ItalicDecorator(plain_text_view)
    print(italic.render('TEST'))

    underline = UnderlineDecorator(plain_text_view)
    print(underline.render('TEST'))

    bold_italic = ItalicDecorator(bold)
    print(bold_italic.render('TEST'))

    bold_italic_underline = UnderlineDecorator(bold_italic)
    print(bold_italic_underline.render('TEST'))
