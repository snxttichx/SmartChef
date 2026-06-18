import streamlit as st
from groq import Groq
import requests
import re
from io import BytesIO
from PIL import Image

# -------------------------
# Language Dictionary
# -------------------------
LANG = {
    "en": {
        # Page / title
        "page_title": "SmartChef - AI Recipe Generator",
        "title": "🍳 SmartChef",
        "subtitle": "### AI-Powered Recipe Generator",
        # Warnings
        "allergy_warning_title": "Allergy Warning:",
        "allergy_warning_body": "Always verify allergy information with actual ingredient labels. If you have severe allergies, consult your doctor.",
        "nutrition_disclaimer_title": "Nutrition Disclaimer:",
        "nutrition_disclaimer_body": "Nutritional values are estimates only. For precise tracking or medical diets, consult a nutritionist.",
        # Sidebar
        "settings": "Settings",
        "api_key_label": "Groq API Key",
        "api_key_help": "Get your free API key from console.groq.com",
        "api_key_success": "✓ API Key provided",
        "api_key_warning": "Please enter your API key",
        "api_key_expander": "🔑 How to get a Groq API Key (FREE)",
        "api_key_steps": """
1. Go to **console.groq.com**  
2. Sign up for a free account  
3. Go to **API Keys**  
4. Click **Create API Key**  
5. Copy & paste it here  
""",
        "how_to_use": "### How to Use",
        "how_to_use_steps": """
1. Enter your Groq API key  
2. Fill in ingredients, time, and preferences  
3. Click **Generate Recipe**  
4. If you want a different dish, click **Regenerate**  
5. If you want a food picture, click **Generate Food Image**  
""",
        "about": "### About",
        "about_body": """
SmartChef creates personalized recipes using:
- Your available ingredients  
- Time constraints  
- Dietary preferences  
- Allergy information  
- AI-generated food images  
- Basic nutritional insights  
""",
        "history": "### History",
        "history_count": "recipes generated",
        "clear_history": "Clear History",
        # Main inputs
        "ingredients_header": "Ingredients & Time",
        "ingredients_label": "Available Ingredients",
        "ingredients_placeholder": "e.g., chicken breast, garlic, coconut milk, lime, rice",
        "time_label": "Cooking Time Available",
        "dish_type_label": "Dish Type",
        "dish_types": ["Main Course", "Snack", "Dessert", "Drink"],
        "equipment_header": "Equipment & Restrictions",
        "equipment_label": "Kitchen Equipment",
        "equipment_options": ["Frying Pan", "Oven", "Pot", "Microwave", "Rice Cooker", "Air Fryer", "Blender", "Toaster", "None (No cooking)"],
        "equipment_default": "Frying Pan",
        "allergies_label": "Food Allergies",
        "allergies_placeholder": "e.g., peanuts, shellfish, dairy",
        "notes_label": "Additional Notes",
        "notes_placeholder": "e.g., spicy, Thai style, vegetarian, low-carb",
        "no_ingredients_warning": "Please enter at least some ingredients",
        # Buttons
        "generate_btn": "Generate Recipe",
        "regenerate_btn": "Regenerate",
        "download_recipe_btn": "Download Recipe",
        "download_image_btn": "Download Image",
        "generate_image_btn": "Generate Food Image",
        # Spinners
        "spinner_recipe": "Creating your recipe...",
        "spinner_regen": "Creating a different recipe...",
        "spinner_image": "Generating food image...",
        # Info
        "enter_api_key": "← Please enter your API key to get started",
        # Recipe display labels
        "label_prep": "Prep",
        "label_cook": "Cook",
        "label_total": "Total",
        "label_level": "Level",
        "label_ingredients": "Ingredients",
        "label_instructions": "Instructions",
        "label_nutrition": "Nutrition Facts",
        "label_chefs_tip": "Chef's Tip",
        "label_na": "N/A",
        # Prompt format headers (used in parser)
        "fmt_recipe_name": "**Recipe Name:**",
        "fmt_dish_type": "**Dish Type:**",
        "fmt_serving_size": "**Serving Size:**",
        "fmt_prep_time": "Prep Time:",
        "fmt_cook_time": "Cook Time:",
        "fmt_total_time": "Total Time:",
        "fmt_difficulty": "**Difficulty:**",
        "fmt_ingredients": "**Ingredients:**",
        "fmt_instructions": "**Instructions:**",
        "fmt_nutrition": "**Nutritional Information",
        "fmt_chefs_tip": "**Chef's Tip:**",
        # Prompt values
        "prompt_serving": "1 person",
        "prompt_difficulty_easy": "Easy",
        "prompt_difficulty_medium": "Medium",
        "prompt_difficulty_hard": "Hard",
        "default_dish_name": "Delicious Dish",
        # Language instruction for LLM
        "lang_instruction": "Respond entirely in English.",
        "image_fail_warning": "Image generation failed on all backends.",
        "image_error": "Could not generate image:",
        "groq_error": "Error initializing Groq client:",
        "recipe_error": "Error generating recipe:",
    },
    "th": {
        # Page / title
        "page_title": "SmartChef - ผู้ช่วยสูตรอาหาร AI",
        "title": "🍳 SmartChef",
        "subtitle": "### ผู้ช่วยสูตรอาหารด้วย AI",
        # Warnings
        "allergy_warning_title": "คำเตือนเรื่องการแพ้อาหาร:",
        "allergy_warning_body": "กรุณาตรวจสอบข้อมูลการแพ้อาหารจากฉลากส่วนผสมจริงเสมอ หากมีอาการแพ้รุนแรง โปรดปรึกษาแพทย์",
        "nutrition_disclaimer_title": "หมายเหตุโภชนาการ:",
        "nutrition_disclaimer_body": "ค่าโภชนาการเป็นเพียงการประมาณเท่านั้น หากต้องการข้อมูลแม่นยำหรือควบคุมอาหารทางการแพทย์ โปรดปรึกษานักโภชนาการ",
        # Sidebar
        "settings": "การตั้งค่า",
        "api_key_label": "Groq API Key",
        "api_key_help": "รับ API key ฟรีได้ที่ console.groq.com",
        "api_key_success": "✓ ใส่ API Key แล้ว",
        "api_key_warning": "กรุณาใส่ API key ของคุณ",
        "api_key_expander": "🔑 วิธีรับ Groq API Key (ฟรี)",
        "api_key_steps": """
1. ไปที่ **console.groq.com**  
2. สมัครบัญชีฟรี  
3. ไปที่ **API Keys**  
4. คลิก **Create API Key**  
5. คัดลอกและวางที่นี่  
""",
        "how_to_use": "### วิธีใช้งาน",
        "how_to_use_steps": """
1. ใส่ Groq API key  
2. กรอกวัตถุดิบ เวลา และความต้องการ  
3. กด **สร้างสูตรอาหาร**  
4. ถ้าอยากได้เมนูอื่น กด **สร้างใหม่**  
5. ถ้าอยากดูรูปอาหาร กด **สร้างภาพอาหาร**  
""",
        "about": "### เกี่ยวกับ",
        "about_body": """
SmartChef สร้างสูตรอาหารเฉพาะบุคคลโดยใช้:
- วัตถุดิบที่คุณมี  
- ข้อจำกัดด้านเวลา  
- ความชอบด้านอาหาร  
- ข้อมูลการแพ้อาหาร  
- รูปภาพอาหารจาก AI  
- ข้อมูลโภชนาการเบื้องต้น  
""",
        "history": "### ประวัติ",
        "history_count": "สูตรอาหารที่สร้าง",
        "clear_history": "ล้างประวัติ",
        # Main inputs
        "ingredients_header": "วัตถุดิบและเวลา",
        "ingredients_label": "วัตถุดิบที่มี",
        "ingredients_placeholder": "เช่น อกไก่ กระเทียม กะทิ มะนาว ข้าว",
        "time_label": "เวลาที่ใช้ทำอาหาร",
        "dish_type_label": "ประเภทอาหาร",
        "dish_types": ["อาหารจานหลัก", "ของว่าง", "ของหวาน", "เครื่องดื่ม"],
        "equipment_header": "อุปกรณ์และข้อจำกัด",
        "equipment_label": "อุปกรณ์ครัว",
        "equipment_options": ["กระทะ", "เตาอบ", "หม้อ", "ไมโครเวฟ", "หม้อหุงข้าว", "แอร์ฟรายเออร์", "เครื่องปั่น", "เครื่องปิ้งขนมปัง", "ไม่มี (ไม่ใช้ไฟ)"],
        "equipment_default": "กระทะ",
        "allergies_label": "อาหารที่แพ้",
        "allergies_placeholder": "เช่น ถั่วลิสง อาหารทะเล นม",
        "notes_label": "หมายเหตุเพิ่มเติม",
        "notes_placeholder": "เช่น เผ็ด สไตล์ไทย มังสวิรัติ คาร์บต่ำ",
        "no_ingredients_warning": "กรุณาใส่วัตถุดิบอย่างน้อยบางส่วน",
        # Buttons
        "generate_btn": "สร้างสูตรอาหาร",
        "regenerate_btn": "สร้างใหม่",
        "download_recipe_btn": "ดาวน์โหลดสูตรอาหาร",
        "download_image_btn": "ดาวน์โหลดรูปภาพ",
        "generate_image_btn": "สร้างภาพอาหาร",
        # Spinners
        "spinner_recipe": "กำลังสร้างสูตรอาหาร...",
        "spinner_regen": "กำลังสร้างสูตรอาหารใหม่...",
        "spinner_image": "กำลังสร้างภาพอาหาร...",
        # Info
        "enter_api_key": "← กรุณาใส่ API key เพื่อเริ่มใช้งาน",
        # Recipe display labels
        "label_prep": "เตรียม",
        "label_cook": "ปรุง",
        "label_total": "รวม",
        "label_level": "ระดับ",
        "label_ingredients": "ส่วนผสม",
        "label_instructions": "วิธีทำ",
        "label_nutrition": "ข้อมูลโภชนาการ",
        "label_chefs_tip": "เคล็ดลับเชฟ",
        "label_na": "ไม่ระบุ",
        # Prompt format headers (used in parser - Thai version)
        "fmt_recipe_name": "**ชื่ออาหาร:**",
        "fmt_dish_type": "**ประเภทอาหาร:**",
        "fmt_serving_size": "**จำนวนที่รับประทาน:**",
        "fmt_prep_time": "เวลาเตรียม:",
        "fmt_cook_time": "เวลาปรุง:",
        "fmt_total_time": "เวลารวม:",
        "fmt_difficulty": "**ระดับความยาก:**",
        "fmt_ingredients": "**ส่วนผสม:**",
        "fmt_instructions": "**วิธีทำ:**",
        "fmt_nutrition": "**ข้อมูลโภชนาการ",
        "fmt_chefs_tip": "**เคล็ดลับเชฟ:**",
        # Prompt values
        "prompt_serving": "1 คน",
        "prompt_difficulty_easy": "ง่าย",
        "prompt_difficulty_medium": "ปานกลาง",
        "prompt_difficulty_hard": "ยาก",
        "default_dish_name": "เมนูอร่อย",
        # Language instruction for LLM
        "lang_instruction": "ตอบทั้งหมดเป็นภาษาไทย รวมถึง header ทุกอัน หน่วยวัด (kcal, g, mg, ml) ให้ใช้ตัวย่อภาษาอังกฤษตามเดิม ค่าตัวเลขโภชนาการให้ใส่แค่ตัวเลขและหน่วยเท่านั้น ห้ามมีคำนำหน้าเช่น 'ประมาณ' หรือ 'approximately'",
        "image_fail_warning": "ไม่สามารถสร้างภาพได้ในทุกช่องทาง",
        "image_error": "ไม่สามารถสร้างภาพได้:",
        "groq_error": "เกิดข้อผิดพลาดในการเชื่อมต่อ Groq:",
        "recipe_error": "เกิดข้อผิดพลาดในการสร้างสูตรอาหาร:",
    },
}

# -------------------------
# Page configuration & CSS
# -------------------------
st.set_page_config(
    page_title="SmartChef - AI Recipe Generator",
    page_icon="🍳",
    layout="wide"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main {
        padding: 2rem;
        background-color: #FFFFFF;
        font-family: 'Inter', sans-serif;
    }
    
    .stButton>button {
        width: 100%;
        background-color: #000000;
        color: white;
        font-weight: 500;
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        border: none;
        transition: all 0.2s ease;
        font-size: 15px;
        letter-spacing: 0.02em;
        height: 3rem;
    }
    
    .stDownloadButton>button {
        width: 100%;
        background-color: #000000;
        color: white;
        font-weight: 500;
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        border: none;
        transition: all 0.2s ease;
        font-size: 15px;
        letter-spacing: 0.02em;
        height: 3rem;
    }
    
    .stButton>button:hover,
    .stDownloadButton>button:hover {
        background-color: #333333;
        transform: translateY(-1px);
    }
    
    .stButton>button:disabled,
    .stDownloadButton>button:disabled {
        background-color: #E0E0E0;
        color: #999999;
        cursor: not-allowed;
        transform: none;
        height: 3rem;
    }
    
    .warning-box {
        background-color: #FEF9E7;
        border-left: 3px solid #F4D03F;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
        font-size: 0.9rem;
    }
    
    .stImage {
        border-radius: 12px;
        overflow: hidden;
    }
    
    h1, h2, h3 {
        font-family: 'Inter', sans-serif;
        font-weight: 600;
        letter-spacing: -0.02em;
    }
    
    .stTextInput>div>div>input,
    .stTextArea>div>div>textarea {
        border-radius: 8px;
        border: 1px solid #E0E0E0;
        font-family: 'Inter', sans-serif;
    }
    
    .stTextInput>div>div>input:focus,
    .stTextArea>div>div>textarea:focus {
        border-color: #000000;
    }
    </style>
    """, unsafe_allow_html=True)

# -------------------------
# Helpers
# -------------------------
def init_groq_client(api_key: str, L: dict):
    """Initialize Groq client with API key."""
    try:
        return Groq(api_key=api_key)
    except Exception as e:
        st.error(f"{L['groq_error']} {str(e)}")
        return None


def generate_food_image(recipe_name: str, dish_type: str, L: dict):
    """Generate food image using Pollinations with fallback."""
    try:
        clean_name = recipe_name.replace("**", "").strip()
        prompt = (
            f"Professional food photography, {clean_name}, {dish_type}, "
            "minimal plating, clean background, high quality, restaurant presentation, "
            "appetizing, detailed"
        )

        import urllib.parse
        encoded_prompt = urllib.parse.quote(prompt)

        apis = [
            f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=768&height=768&nologo=true&enhance=true",
            f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=768&height=768&nologo=true",
            f"https://pollinations.ai/p/{encoded_prompt}?width=768&height=768"
        ]

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        }

        for i, url in enumerate(apis):
            try:
                resp = requests.get(url, headers=headers, timeout=60, verify=True, allow_redirects=True)

                if resp.status_code == 200 and len(resp.content) > 1000:
                    ctype = resp.headers.get("content-type", "")
                    if "image" in ctype or len(resp.content) > 5000:
                        img = Image.open(BytesIO(resp.content))
                        img.verify()
                        img = Image.open(BytesIO(resp.content))
                        return img
                if i < len(apis) - 1:
                    continue

            except Exception:
                if i < len(apis) - 1:
                    continue
                else:
                    st.warning(L["image_fail_warning"])
        return None

    except Exception as e:
        st.error(f"{L['image_error']} {str(e)}")
        return None


def generate_recipe(
    client,
    ingredients: str,
    time_limit: int,
    dish_type: str,
    equipment: str,
    allergies: str,
    notes: str,
    L: dict,
    is_regenerate: bool = False,
):
    """Generate recipe using Groq API."""
    regeneration_instruction = ""
    if is_regenerate:
        regeneration_instruction = """

CRITICAL REGENERATION REQUIREMENT:
You MUST create a COMPLETELY DIFFERENT recipe from any previous attempts.
- Use a DIFFERENT cooking method (if previous was stir-fry, try baking, steaming, or soup)
- Create a DIFFERENT flavor profile (if previous was spicy Thai, try mild Italian or tangy Mexican)
- Choose a DIFFERENT main preparation style
- Give it a COMPLETELY DIFFERENT name
- Vary the ingredient combinations creatively
This must feel like an entirely new dish, not a variation of the previous recipe."""

    lang_instruction = L["lang_instruction"]
    fmt = L  # shorthand

    prompt = f"""You are an expert chef assistant with nutritional knowledge. Generate a delicious, practical recipe based on these requirements:

Ingredients available: {ingredients}
Cooking time: {time_limit} minutes
Dish type: {dish_type}
Available equipment: {equipment}
Allergies: {allergies if allergies else "None"}
Additional notes: {notes if notes else "None"}
Serving size: {fmt['prompt_serving']}
{regeneration_instruction}

{lang_instruction}

Create a recipe that:
1. Uses ONLY the ingredients listed (or common pantry staples like salt, pepper, oil, sugar)
2. Can be completed within the time limit
3. Matches the dish type selected (appropriate portion and style)
4. Is portioned for EXACTLY 1 person
5. Uses only the available cooking equipment
6. STRICTLY AVOIDS all allergens listed (this is critical for safety)
7. Is flavorful and satisfying
8. Has clear, beginner-friendly instructions

Format the output EXACTLY as:

{fmt['fmt_recipe_name']} [creative, appetizing name]

{fmt['fmt_dish_type']} {dish_type}
{fmt['fmt_serving_size']} {fmt['prompt_serving']}

**{"เวลา" if fmt['fmt_prep_time'].startswith("เวลา") else "Time"}:**
- {fmt['fmt_prep_time']} [X minutes]
- {fmt['fmt_cook_time']} [X minutes]
- {fmt['fmt_total_time']} [X minutes]

{fmt['fmt_difficulty']} [{fmt['prompt_difficulty_easy']}/{fmt['prompt_difficulty_medium']}/{fmt['prompt_difficulty_hard']}]

{fmt['fmt_ingredients']}
[List with precise measurements for 1 serving]

{fmt['fmt_instructions']}
[Numbered steps, clear and detailed for beginners]

{fmt['fmt_nutrition']} (per serving):**
- {"แคลอรี่" if lang_instruction.startswith("ตอบ") else "Calories"}: [X kcal]
- {"โปรตีน" if lang_instruction.startswith("ตอบ") else "Protein"}: [X g]
- {"คาร์โบไฮเดรต" if lang_instruction.startswith("ตอบ") else "Carbohydrates"}: [X g]
- {"ไขมัน" if lang_instruction.startswith("ตอบ") else "Fat"}: [X g]
- {"ใยอาหาร" if lang_instruction.startswith("ตอบ") else "Fiber"}: [X g]
- {"โซเดียม" if lang_instruction.startswith("ตอบ") else "Sodium"}: [X mg]

{fmt['fmt_chefs_tip']} [One helpful suggestion]

Note: Nutritional values are estimates based on standard ingredient data."""

    try:
        resp = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert chef assistant who creates personalized, safe, "
                        "and delicious recipes. When asked to regenerate, you always create "
                        "completely different recipes with different cooking methods and "
                        "flavor profiles."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.9 if is_regenerate else 0.7,
            max_tokens=2000,
        )
        return resp.choices[0].message.content
    except Exception as e:
        st.error(f"{L['recipe_error']} {str(e)}")
        return None


def extract_recipe_name(recipe_text: str, L: dict) -> str:
    """Extract recipe name from the generated recipe text."""
    fmt_key = L["fmt_recipe_name"]
    for line in recipe_text.split("\n"):
        if fmt_key in line:
            return line.split(fmt_key)[-1].strip()
    return L["default_dish_name"]


def display_formatted_recipe(recipe_text: str, L: dict):
    """Display recipe with modern minimal formatting."""
    lines = recipe_text.split("\n")

    recipe_name = ""
    dish_type = ""
    serving_size = ""
    prep_time = ""
    cook_time = ""
    total_time = ""
    difficulty = ""

    in_ingredients = False
    in_instructions = False
    in_nutrition = False

    ingredients = []
    instructions = []
    nutrition_lines = []
    chef_tip = ""

    fmt = L

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue

        if fmt["fmt_recipe_name"] in line:
            recipe_name = line.split(fmt["fmt_recipe_name"])[-1].strip()
        elif fmt["fmt_dish_type"] in line:
            dish_type = line.split(fmt["fmt_dish_type"])[-1].strip()
        elif fmt["fmt_serving_size"] in line:
            serving_size = line.split(fmt["fmt_serving_size"])[-1].strip()
        elif fmt["fmt_prep_time"] in line:
            m = re.search(r"(\d+)\s*(?:minutes?|นาที)", line)
            if m:
                prep_time = m.group(1) + " min"
        elif fmt["fmt_cook_time"] in line:
            m = re.search(r"(\d+)\s*(?:minutes?|นาที)", line)
            if m:
                cook_time = m.group(1) + " min"
        elif fmt["fmt_total_time"] in line:
            m = re.search(r"(\d+)\s*(?:minutes?|นาที)", line)
            if m:
                total_time = m.group(1) + " min"
        elif fmt["fmt_difficulty"] in line:
            difficulty = line.split(fmt["fmt_difficulty"])[-1].strip()
        elif fmt["fmt_ingredients"] in line:
            in_ingredients = True
            in_instructions = False
            in_nutrition = False
        elif fmt["fmt_instructions"] in line:
            in_ingredients = False
            in_instructions = True
            in_nutrition = False
        elif fmt["fmt_nutrition"] in line:
            in_ingredients = False
            in_instructions = False
            in_nutrition = True
        elif fmt["fmt_chefs_tip"] in line:
            chef_tip = line.split(fmt["fmt_chefs_tip"])[-1].strip()
            in_nutrition = False
        elif in_ingredients and line.startswith("-"):
            ingredients.append(line[1:].strip())
        elif in_instructions and (line[0].isdigit() or line.startswith("-")):
            instruction = re.sub(r"^\d+\.?\s*", "", line)
            instruction = instruction.replace("-", "").strip()
            if instruction:
                instructions.append(instruction)
        elif in_nutrition and "-" in line:
            nutrition_lines.append(line[1:].strip() if line.startswith("-") else line)

    # Header
    st.markdown(
        f"""
        <div style="margin-bottom: 3rem;">
            <h1 style="font-size: 2.5rem; font-weight: 600; color: #000; margin-bottom: 0.5rem; letter-spacing: -0.03em;">
                {recipe_name}
            </h1>
            <div style="color: #666; font-size: 1rem; font-weight: 400;">
                {dish_type} • {serving_size}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Time & difficulty
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(
            f"""
            <div style="text-align: center;">
                <div style="color: #999; font-size: 0.75rem; text-transform: uppercase;
                    letter-spacing: 0.1em; margin-bottom: 0.5rem;">{L['label_prep']}</div>
                <div style="font-size: 1.5rem; font-weight: 600; color: #000;">{prep_time or L['label_na']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
            <div style="text-align: center;">
                <div style="color: #999; font-size: 0.75rem; text-transform: uppercase;
                    letter-spacing: 0.1em; margin-bottom: 0.5rem;">{L['label_cook']}</div>
                <div style="font-size: 1.5rem; font-weight: 600; color: #000;">{cook_time or L['label_na']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f"""
            <div style="text-align: center;">
                <div style="color: #999; font-size: 0.75rem; text-transform: uppercase;
                    letter-spacing: 0.1em; margin-bottom: 0.5rem;">{L['label_total']}</div>
                <div style="font-size: 1.5rem; font-weight: 600; color: #000;">{total_time or L['label_na']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with col4:
        st.markdown(
            f"""
            <div style="text-align: center;">
                <div style="color: #999; font-size: 0.75rem; text-transform: uppercase;
                    letter-spacing: 0.1em; margin-bottom: 0.5rem;">{L['label_level']}</div>
                <div style="font-size: 1.1rem; font-weight: 500; color: #000;
                    background-color: #F5F5F5; padding: 0.3rem 1rem; border-radius: 20px;
                    display: inline-block;">{difficulty or L['label_na']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        '<hr style="margin: 3rem 0; border: none; border-top: 1px solid #E0E0E0;">',
        unsafe_allow_html=True,
    )

    # Ingredients
    st.markdown(
        f'<h2 style="font-size: 1.5rem; font-weight: 600; color: #000; margin-bottom: 1.5rem;">{L["label_ingredients"]}</h2>',
        unsafe_allow_html=True,
    )
    for ing in ingredients:
        st.markdown(
            f'<div style="padding: 0.75rem 0; border-bottom: 1px solid #F5F5F5; color: #333; font-size: 1rem;">• {ing}</div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        '<hr style="margin: 3rem 0; border: none; border-top: 1px solid #E0E0E0;">',
        unsafe_allow_html=True,
    )

    # Instructions
    st.markdown(
        f'<h2 style="font-size: 1.5rem; font-weight: 600; color: #000; margin-bottom: 1.5rem;">{L["label_instructions"]}</h2>',
        unsafe_allow_html=True,
    )
    for idx, step in enumerate(instructions, 1):
        st.markdown(
            f"""
            <div style="display: flex; gap: 1.5rem; margin-bottom: 1.5rem;
                padding-bottom: 1.5rem; border-bottom: 1px solid #F5F5F5;">
                <div style="font-size: 1.25rem; font-weight: 600; color: #CCC;
                    flex-shrink: 0; width: 30px;">{idx}</div>
                <div style="flex: 1; color: #333; font-size: 1rem; line-height: 1.7;
                    padding-top: 0.15rem;">{step}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Nutrition
    if nutrition_lines:
        st.markdown(
            '<hr style="margin: 3rem 0; border: none; border-top: 1px solid #E0E0E0;">',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<h2 style="font-size: 1.5rem; font-weight: 600; color: #000; margin-bottom: 1.5rem;">{L["label_nutrition"]}</h2>',
            unsafe_allow_html=True,
        )

        nutrition_data = {}
        for line in nutrition_lines:
            if ":" in line:
                key, val = line.split(":", 1)
                nutrition_data[key.strip()] = val.strip()

        cols = st.columns(3)
        for idx, (key, val) in enumerate(nutrition_data.items()):
            with cols[idx % 3]:
                st.markdown(
                    f"""
                    <div style="text-align: center; padding: 1.5rem; background-color: #FAFAFA;
                        border-radius: 8px; margin-bottom: 1rem;">
                        <div style="font-size: 0.75rem; color: #999; text-transform: uppercase;
                            letter-spacing: 0.1em; margin-bottom: 0.5rem;">{key}</div>
                        <div style="font-size: 1.75rem; font-weight: 600; color: #000;">{val}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    # Chef's tip
    if chef_tip:
        st.markdown(
            '<hr style="margin: 3rem 0; border: none; border-top: 1px solid #E0E0E0;">',
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
            <div style="background-color: #FAFAFA; padding: 2rem; border-radius: 8px;
                border-left: 3px solid #000;">
                <div style="font-size: 0.85rem; color: #999; text-transform: uppercase;
                    letter-spacing: 0.1em; margin-bottom: 0.75rem; font-weight: 500;">
                    {L['label_chefs_tip']}
                </div>
                <div style="font-size: 1.05rem; color: #333; line-height: 1.7;">
                    {chef_tip}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# -------------------------
# Main app
# -------------------------
def main():
    # Language selector (must come first — before all other sidebar content)
    with st.sidebar:
        lang_choice = st.radio("🌐 Language / ภาษา", ["English", "ภาษาไทย"], horizontal=True)

    L = LANG["th"] if lang_choice == "ภาษาไทย" else LANG["en"]

    st.title(L["title"])
    st.markdown(L["subtitle"])

    # Warnings
    st.markdown(
        f"""
        <div class="warning-box">
            <strong>{L['allergy_warning_title']}</strong> {L['allergy_warning_body']}
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="warning-box">
            <strong>{L['nutrition_disclaimer_title']}</strong> {L['nutrition_disclaimer_body']}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Sidebar (continued)
    with st.sidebar:
        st.header(L["settings"])
        api_key = st.text_input(
            L["api_key_label"],
            type="password",
            help=L["api_key_help"],
        )

        if api_key:
            st.success(L["api_key_success"])
        else:
            st.warning(L["api_key_warning"])
            with st.expander(L["api_key_expander"]):
                st.markdown(L["api_key_steps"])

        st.markdown("---")
        st.markdown(L["how_to_use"])
        st.markdown(L["how_to_use_steps"])

        st.markdown("---")
        st.markdown(L["about"])
        st.markdown(L["about_body"])

    if not api_key:
        st.info(L["enter_api_key"])
        return

    client = init_groq_client(api_key, L)
    if not client:
        return

    # Layout inputs
    col1, col2 = st.columns(2)

    with col1:
        st.subheader(L["ingredients_header"])
        ingredients = st.text_area(
            L["ingredients_label"],
            placeholder=L["ingredients_placeholder"],
            height=100,
        )
        time_limit = st.selectbox(
            L["time_label"], options=[15, 30, 45, 60, 90, 120], index=1
        )
        dish_type = st.selectbox(
            L["dish_type_label"], options=L["dish_types"]
        )

    with col2:
        st.subheader(L["equipment_header"])
        equipment_sel = st.multiselect(
            L["equipment_label"],
            options=L["equipment_options"],
            default=[L["equipment_default"]],
        )
        allergies = st.text_input(
            L["allergies_label"], placeholder=L["allergies_placeholder"]
        )
        notes = st.text_area(
            L["notes_label"],
            placeholder=L["notes_placeholder"],
            height=80,
        )

    if not ingredients:
        st.warning(L["no_ingredients_warning"])
        return

    # Session state
    if "recipe_history" not in st.session_state:
        st.session_state.recipe_history = []
    if "current_recipe" not in st.session_state:
        st.session_state.current_recipe = None
    if "current_image" not in st.session_state:
        st.session_state.current_image = None
    if "current_inputs" not in st.session_state:
        st.session_state.current_inputs = None

    # Buttons: Generate / Regenerate
    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        if st.button(L["generate_btn"], type="primary", use_container_width=True):
            with st.spinner(L["spinner_recipe"]):
                inputs = {
                    "ingredients": ingredients,
                    "time_limit": time_limit,
                    "dish_type": dish_type,
                    "equipment": ", ".join(equipment_sel) if equipment_sel else "Basic kitchen tools",
                    "allergies": allergies,
                    "notes": notes,
                }
                st.session_state.current_inputs = inputs

                recipe = generate_recipe(
                    client,
                    inputs["ingredients"],
                    inputs["time_limit"],
                    inputs["dish_type"],
                    inputs["equipment"],
                    inputs["allergies"],
                    inputs["notes"],
                    L,
                    is_regenerate=False,
                )

                if recipe:
                    st.session_state.current_recipe = recipe
                    st.session_state.recipe_history.append(recipe)
                    st.session_state.current_image = None

            st.rerun()

    with col_btn2:
        if st.session_state.current_recipe:
            if st.button(L["regenerate_btn"], type="secondary", use_container_width=True):
                with st.spinner(L["spinner_regen"]):
                    inputs = st.session_state.current_inputs
                    recipe = generate_recipe(
                        client,
                        inputs["ingredients"],
                        inputs["time_limit"],
                        inputs["dish_type"],
                        inputs["equipment"],
                        inputs["allergies"],
                        inputs["notes"],
                        L,
                        is_regenerate=True,
                    )

                    if recipe:
                        st.session_state.current_recipe = recipe
                        st.session_state.recipe_history.append(recipe)
                        st.session_state.current_image = None

                st.rerun()

    # Display recipe & image
    if st.session_state.current_recipe:
        st.markdown("<br><br>", unsafe_allow_html=True)

        recipe_text = st.session_state.current_recipe
        recipe_name = extract_recipe_name(recipe_text, L)
        has_image = isinstance(st.session_state.current_image, Image.Image)

        if has_image:
            col_img, col_recipe = st.columns([4, 6], gap="large")
            with col_img:
                st.image(st.session_state.current_image, use_container_width=True)
            with col_recipe:
                display_formatted_recipe(recipe_text, L)
        else:
            display_formatted_recipe(recipe_text, L)

        st.markdown("<br>", unsafe_allow_html=True)

        # Download & image buttons
        col_dl1, col_dl2, col_dl3 = st.columns(3)

        with col_dl1:
            st.download_button(
                label=L["download_recipe_btn"],
                data=recipe_text,
                file_name=f"{recipe_name.lower().replace(' ', '_')}.txt",
                mime="text/plain",
                use_container_width=True,
            )

        with col_dl2:
            if has_image:
                buf = BytesIO()
                st.session_state.current_image.save(buf, format="PNG")
                byte_im = buf.getvalue()
                st.download_button(
                    label=L["download_image_btn"],
                    data=byte_im,
                    file_name=f"{recipe_name.lower().replace(' ', '_')}.png",
                    mime="image/png",
                    use_container_width=True,
                )
            else:
                st.button(L["download_image_btn"], disabled=True, use_container_width=True)

        with col_dl3:
            if st.button(L["generate_image_btn"], use_container_width=True):
                if st.session_state.current_inputs:
                    with st.spinner(L["spinner_image"]):
                        img = generate_food_image(
                            recipe_name, st.session_state.current_inputs["dish_type"], L
                        )
                        st.session_state.current_image = img
                st.rerun()

    # History in sidebar
    if len(st.session_state.recipe_history) > 1:
        with st.sidebar:
            st.markdown("---")
            st.markdown(L["history"])
            st.markdown(f"{len(st.session_state.recipe_history)} {L['history_count']}")
            if st.button(L["clear_history"]):
                st.session_state.recipe_history = []
                st.session_state.current_recipe = None
                st.session_state.current_image = None
                st.session_state.current_inputs = None
                st.rerun()


if __name__ == "__main__":
    main()