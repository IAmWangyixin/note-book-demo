import os
os.environ["HTTP_PROXY"] = "http://127.0.0.1:58508"  # 替换为你的代理地址
os.environ["HTTPS_PROXY"] = "http://127.0.0.1:58508"

from deep_translator import GoogleTranslator

def translate_text(text, target_lang='en', source_lang='auto'):
    """
    翻译文本函数
    
    参数:
        text (str): 需要翻译的文本
        target_lang (str): 目标语言代码 (默认为英语'en')
        source_lang (str): 源语言代码 (默认为'auto'自动检测)
    
    返回:
        str: 翻译后的文本
    """
    try:
        translator = GoogleTranslator(source=source_lang, target=target_lang)
        translation = translator.translate(text)
        return translation
    except Exception as e:
        return f"翻译出错: {str(e)}"

# 使用示例
if __name__ == "__main__":
    # 测试翻译
    text_to_translate = "你好，世界！"

    # 中文翻译为越南语
    english_text = translate_text(text_to_translate, target_lang='vietnamese', source_lang='chinese (simplified)')
    print(f"中译越南: {english_text}")