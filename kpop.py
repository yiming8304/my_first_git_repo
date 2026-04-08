import streamlit as st
import math
import pandas as pd

# 页面基础配置
st.set_page_config(page_title="五系动物人格匹配器", page_icon="🐾", layout="centered")
st.title("🐾 五系动物人格匹配器")
st.markdown("### 请根据你的真实情况,为5项特质打分(0-10分,分数越高越符合）")

name = st.text_input("输入你的代号：", "kpop")

# ---------------------- 1. 特质滑块（5个维度，对应5种动物的核心特质） ----------------------
# 维度设计：每个维度对应一种动物的核心标签，同时覆盖其他动物的特质
independent = st.slider("🔹 独立高冷（不依赖他人，有自己的节奏）", 0, 10, 5)
cunning = st.slider("🔸 机敏聪慧（反应快，擅长观察和变通）", 0, 10, 5)
gentle = st.slider("🔹 温柔治愈（性格软，共情力强，安静温和）", 0, 10, 5)
loyal = st.slider("🔸 忠诚热情（重感情，开朗外向，行动力强）", 0, 10, 5)
shy = st.slider("🔹 软萌胆小（害羞敏感，慢热，喜欢安静）", 0, 10, 5)

# 用户坐标：5维向量
user = [independent, cunning, gentle, loyal, shy]

# ---------------------- 2. 6种动物的标准锚点（5维坐标，保证区分度） ----------------------
# 锚点逻辑：核心特质拉满，其他特质对应动物性格，避免混淆
cat_type   = [10, 7, 6, 3, 4]  # 🐱 猫系：独立拉满，机敏+温柔，低忠诚+胆小
fox_type   = [7, 10, 4, 6, 3]  # 🦊 狐系：机敏拉满，独立+忠诚，低温柔+胆小
deer_type  = [5, 6, 10, 5, 7]  # 🦌 鹿系：温柔拉满，胆小，中等其他
dog_type   = [3, 5, 7, 10, 4]  # 🐶 犬系：忠诚拉满，温柔，低独立+机敏+胆小
rabbit_type = [4, 6, 8, 5, 10] # 🐰 兔系：胆小软萌拉满，温柔，中等其他
tiger_type = [8, 7, 4, 8, 2]   # 🐯 虎系：独立+忠诚，勇敢自信，低温柔+胆小

# ---------------------- 3. 计算欧氏距离 + 匹配逻辑 ----------------------
if st.button("开始匹配我的动物系！", type="primary"):
    # 计算用户到5个锚点的5维欧氏距离
    dist_cat = math.sqrt(
        (user[0] - cat_type[0])**2 +
        (user[1] - cat_type[1])**2 +
        (user[2] - cat_type[2])**2 +
        (user[3] - cat_type[3])**2 +
        (user[4] - cat_type[4])**2
    )
    dist_fox = math.sqrt(
        (user[0] - fox_type[0])**2 +
        (user[1] - fox_type[1])**2 +
        (user[2] - fox_type[2])**2 +
        (user[3] - fox_type[3])**2 +
        (user[4] - fox_type[4])**2
    )
    dist_deer = math.sqrt(
        (user[0] - deer_type[0])**2 +
        (user[1] - deer_type[1])**2 +
        (user[2] - deer_type[2])**2 +
        (user[3] - deer_type[3])**2 +
        (user[4] - deer_type[4])**2
    )
    dist_dog = math.sqrt(
        (user[0] - dog_type[0])**2 +
        (user[1] - dog_type[1])**2 +
        (user[2] - dog_type[2])**2 +
        (user[3] - dog_type[3])**2 +
        (user[4] - dog_type[4])**2
    )
    dist_rabbit = math.sqrt(
        (user[0] - rabbit_type[0])**2 +
        (user[1] - rabbit_type[1])**2 +
        (user[2] - rabbit_type[2])**2 +
        (user[3] - rabbit_type[3])**2 +
        (user[4] - rabbit_type[4])**2
    )
    dist_tiger = math.sqrt(
        (user[0] - tiger_type[0])**2 +
        (user[1] - tiger_type[1])**2 +
        (user[2] - tiger_type[2])**2 +
        (user[3] - tiger_type[3])**2 +
        (user[4] - tiger_type[4])**2
    )

    # 找到最小距离，确定匹配类型
    min_dist = min(dist_cat, dist_fox, dist_deer, dist_dog, dist_rabbit, dist_tiger)

    # ---------------------- 4. 结果展示（适配校园/小学场景，性格+科普） ----------------------
    if min_dist == dist_cat:
        st.balloons()
        st.success("### 🐱 你是【猫系】人格！")
        st.markdown("""
        ✨ **猫系特质**：独立高冷，有自己的小世界，不喜欢被束缚  
        💡 **性格标签**：慢热、傲娇、观察力强、有主见、外冷内热  
        🎒 **校园表现**：喜欢独处，有自己的学习节奏，是班级里的「独行小天才」
        """)
    elif min_dist == dist_fox:
        st.balloons()
        st.success("### 🦊 你是【狐系】人格！")
        st.markdown("""
        ✨ **狐系特质**：机敏聪慧，反应超快，擅长观察和变通  
        💡 **性格标签**：机灵、社交力强、有谋略、好奇心旺盛、适应力强  
        🎒 **校园表现**：班级里的「小机灵鬼」，擅长解决问题，人缘超好
        """)
    elif min_dist == dist_deer:
        st.balloons()
        st.success("### 🦌 你是【鹿系】人格！")
        st.markdown("""
        ✨ **鹿系特质**：温柔治愈，共情力拉满，安静又善良  
        💡 **性格标签**：温柔、善良、有同理心、安静、气质干净  
        🎒 **校园表现**：班级里的「暖心小天使」，同学有困难都会主动帮忙
        """)
    elif min_dist == dist_dog:
        st.balloons()
        st.success("### 🐶 你是【犬系】人格！")
        st.markdown("""
        ✨ **犬系特质**：忠诚热情，开朗外向，永远充满活力  
        💡 **性格标签**：忠诚、开朗、热情、行动力强、重感情  
        🎒 **校园表现**：班级里的「活力担当」，班级活动的积极分子，朋友超多
        """)
    elif min_dist == dist_tiger:
        st.balloons()
        st.success("### 🐯 你是【虎系】人格！")
        st.markdown("""
        ✨ **虎系特质**：勇敢自信，独立果断，有领导力  
        💡 **性格标签**：勇敢、自信、独立、果断、有领导力、责任感强  
        🎒 **校园表现**：班级里的「小领袖」，做事有担当，同学们的主心骨
        """)
    else:
        st.balloons()
        st.success("### 🐰 你是【兔系】人格！")
        st.markdown("""
        ✨ **兔系特质**：软萌胆小，害羞敏感，慢热又可爱  
        💡 **性格标签**：软萌、害羞、敏感、慢热、可爱、细心  
        🎒 **校园表现**：班级里的「软萌小可爱」，安静认真，做事细心
        """)

    # ---------------------- 5. 特质得分可视化（直观展示，适配教学） ----------------------
    st.subheader("📊 你的5项特质得分分布")
    df = pd.DataFrame({
        "特质": ["独立高冷", "机敏聪慧", "温柔治愈", "忠诚热情", "软萌胆小"],
        "分数": [independent, cunning, gentle, loyal, shy]
    })
    st.bar_chart(df.set_index("特质"))

    # ---------------------- 6. 拓展：同系好友匹配（班级互动功能） ----------------------
    st.subheader("👯 找你的同系小伙伴！")
    st.info("""
    猫系适合和：狐系、鹿系做朋友（同频不打扰）  
    狐系适合和：猫系、犬系做朋友（互补又合拍）  
    鹿系适合和：兔系、犬系做朋友（温柔互相治愈）  
    犬系适合和：狐系、鹿系做朋友（热情带动氛围）  
    兔系适合和：鹿系、猫系做朋友（安静互相陪伴）  
    虎系适合和：犬系、狐系做朋友（互补又有共同目标）
    """)