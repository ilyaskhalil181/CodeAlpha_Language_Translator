import webview
from deep_translator import GoogleTranslator
import json

class Api:
    def translate_text(self, text, target_lang):
        if not text.strip():
            return {"status": "error", "result": "Please enter some text."}
        
        # Mapping names to codes
        lang_map = {
            "Urdu": "ur", "Spanish": "es", "French": "fr", 
            "German": "de", "Arabic": "ar", "Hindi": "hi"
        }
        code = lang_map.get(target_lang, "ur")
        
        try:
            # Execute AI Translation
            translated = GoogleTranslator(source='auto', target=code).translate(text)
            
            # Determine text direction for the UI
            direction = "rtl" if code in ["ur", "ar"] else "ltr"
            align = "right" if code in ["ur", "ar"] else "left"
            
            return {"status": "success", "result": translated, "dir": direction, "align": align}
        except Exception as e:
            return {"status": "error", "result": str(e)}

# Beautiful HTML/CSS Modern Dark Dashboard Interface
HTML_UI = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #1e1e2e;
            color: #cdd6f4;
            margin: 0;
            padding: 25px;
        }
        .header {
            text-align: center;
            color: #89b4fa;
            font-size: 22px;
            font-weight: bold;
            margin-bottom: 20px;
        }
        label {
            font-size: 14px;
            color: #a6adc8;
            display: block;
            margin-bottom: 5px;
        }
        textarea {
            width: 95%;
            height: 100px;
            background-color: #2d2d3d;
            border: 1px solid #45475a;
            border-radius: 8px;
            color: white;
            padding: 12px;
            font-size: 15px;
            resize: none;
            outline: none;
        }
        .control-row {
            margin: 15px 0;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        select {
            background-color: #313244;
            color: white;
            padding: 8px 15px;
            border: 1px solid #45475a;
            border-radius: 6px;
            font-size: 14px;
            outline: none;
        }
        button {
            background-color: #a6e3a1;
            color: #11111b;
            border: none;
            padding: 10px 20px;
            font-size: 14px;
            font-weight: bold;
            border-radius: 6px;
            cursor: pointer;
            transition: 0.2s;
        }
        button:hover {
            background-color: #94e2d5;
        }
        #outputBox {
            background-color: #2d2d3d;
            border: 1px solid #45475a;
            border-radius: 8px;
            min-height: 100px;
            padding: 12px;
            font-size: 18px;
            color: #a6e3a1;
            white-space: pre-wrap;
        }
    </style>
</head>
<body>

    <div class="header">🌍 CodeAlpha AI Premium Translator</div>
    
    <label>Paste your English text or paragraph below:</label>
    <textarea id="inputText" placeholder="Type or paste text here..."></textarea>
    
    <div class="control-row">
        <div>
            <label style="display:inline; margin-right:10px;">Target Language:</label>
            <select id="targetLang">
                <option value="Urdu">Urdu (اردو)</option>
                <option value="Spanish">Spanish</option>
                <option value="French">French</option>
                <option value="German">German</option>
                <option value="Arabic">Arabic (العربية)</option>
                <option value="Hindi">Hindi</option>
            </select>
        </div>
        <button onclick="triggerTranslation()">Translate Text ✨</button>
    </div>
    
    <label>AI Translated Result:</label>
    <div id="outputBox"></div>

    <script>
        function triggerTranslation() {
            var text = document.getElementById('inputText').value;
            var lang = document.getElementById('targetLang').value;
            
            document.getElementById('outputBox').innerText = "Processing AI Translation...";
            document.getElementById('outputBox').style.textAlign = "left";
            document.getElementById('outputBox').dir = "ltr";
            
            pywebview.api.translate_text(text, lang).then(function(response) {
                var box = document.getElementById('outputBox');
                if (response.status === "success") {
                    box.dir = response.dir;
                    box.style.textAlign = response.align;
                    box.innerText = response.result;
                } else {
                    box.style.color = "#f38ba8";
                    box.innerText = "Error: " + response.result;
                }
            });
        }
    </script>
</body>
</html>
"""

if __name__ == "__main__":
    api = Api()
    # Opens a gorgeous window running the premium HTML UI natively
    webview.create_window("CodeAlpha AI Dynamic Translator", html=HTML_UI, js_api=api, width=680, height=550)
    webview.start()