"""16タイプ（MBTI風の4文字）の説明文と、各キャラをそのタイプにした理由。
各キャラのタイプそのものは char_profiles.py の mbti。
「MBTI」は商標なので、商品名やプラン名には使わない（本文での説明に使うだけ）。
"""

# グループ: (英語名, 日本語名, 色)  色はよく見かける4色分けに合わせる
GROUPS = {
 'NT': ('Thinkers', '考える派', '#7d55a3'),
 'NF': ('Heart-led', '想う派', '#2e9461'),
 'SJ': ('Keepers', '守る派', '#2f86a6'),
 'SP': ('Movers', '動く派', '#b9841a'),
}

def group(t):
    if t[1:3] == 'NT': return 'NT'
    if t[1:3] == 'NF': return 'NF'
    return 'SJ' if t[3] == 'J' else 'SP'

# タイプの説明 (英語, 日本語)
TYPES = {
 'INTJ': ("The strategist. Thinks several moves ahead and walks quietly toward a long-range goal.",
          "先を読んで計画を立てる、戦略家タイプ。一人で深く考え、目標に向かって静かに進む。"),
 'INTP': ("The researcher. Keeps asking \"why?\" and loves to work out how things really work.",
          "「なぜ？」を考え続ける、研究者タイプ。冷静で、物事の仕組みを解き明かすのが好き。"),
 'ENTJ': ("The leader. Sets a goal, rallies people around it and gets results.",
          "目標を決めて周りを動かす、リーダータイプ。行動力があり、効率よく結果を出す。"),
 'ENTP': ("The inventor. Quick-witted, full of ideas and happy to say what she really thinks.",
          "アイデアと議論が好きな、発明家タイプ。頭の回転が速く、思ったことをはっきり言う。"),
 'INFJ': ("The quiet idealist. Reads people's hearts and looks for the meaning beneath things.",
          "人の心を見抜く、静かな理想家タイプ。物事の奥にある意味を大切にする。"),
 'INFP': ("The romantic. Gentle and dreamy, and fiercely loyal to what she loves.",
          "やさしく夢見る、ロマンチストタイプ。自分の気持ちや大事なものに一途。"),
 'ENFJ': ("The mentor. Encourages others, leads warmly and brings out the best in people.",
          "みんなを励まして導く、先生タイプ。面倒見がよく、人の良さを引き出す。"),
 'ENFP': ("The spark. Curious and talkative, always excited by something new.",
          "好奇心いっぱいの、盛り上げ役タイプ。人と話すのが好きで、新しいことにわくわくする。"),
 'ISTJ': ("The steady craftswoman. Keeps her promises and builds things step by step.",
          "まじめでコツコツ型の、職人タイプ。約束を守り、着実に積み上げる。"),
 'ISFJ': ("The protector. Kind and modest, quietly looking after everyone around her.",
          "周りをそっと支える、守り手タイプ。やさしく控えめで、細やかに気を配る。"),
 'ESTJ': ("The organiser. Clear and fair, she values rules and gets things done properly.",
          "決まりを大事にする、まとめ役タイプ。はっきりしていて、物事をきちんと進める。"),
 'ESFJ': ("The host. Sociable and caring, she makes sure everyone gets along.",
          "人と人をつなぐ、お世話役タイプ。社交的で、みんなが仲良くいられるよう気を配る。"),
 'ISTP': ("The lone artisan. Cool and capable, she does things her own way.",
          "一人で何でもこなす、職人肌タイプ。クールで、自分のやり方を貫く。"),
 'ISFP': ("The free artist. Gentle and light on her feet, guided by her own senses.",
          "自由でやさしい、芸術家タイプ。自分の感覚を大切に、身軽に生きる。"),
 'ESTP': ("The trailblazer. Bold and quick to act, she figures things out on the move.",
          "まず動いて道を切りひらく、挑戦者タイプ。大胆で、行動しながら考える。"),
 'ESFP': ("The life of the party. Lives in the moment and makes everyone around her smile.",
          "その場を明るくする、人気者タイプ。今を楽しみ、周りも楽しませる。"),
}

# 4文字それぞれの意味 (英語, 日本語)
LETTERS = {
 'E': ('Outgoing', '外向'), 'I': ('Inward', '内向'),
 'S': ('Hands-on', '感覚'), 'N': ('Big-picture', '直観'),
 'T': ('Logic', '思考'), 'F': ('Feeling', '感情'),
 'J': ('Planner', '計画'), 'P': ('Go-with-the-flow', '柔軟'),
}

# このキャラをこのタイプにした理由 (英語, 日本語)
WHY = {
 'pleiades': ("\"There's a story behind everything\": she looks for the meaning beneath the surface (N). A quiet reader (I) with graceful poise (J).",
              "「どんなものにも物語がある」と、物事の奥の意味を見る（N）。本を読む静かな子で（I）、品のある落ち着き（J）。"),
 'net': ("\"One step, then the next one\": she builds things up patiently (S, J). Honest and straight (T), and not one for many words (I).",
         "「一歩ずつ」とコツコツ積み上げる（S・J）。まっすぐで正直（T）。口数は多くない（I）。"),
 'beak': ("She loves to chat (E) and her stories keep branching out (N). Charming and eager to delight her listeners (F).",
          "おしゃべり好きで（E）、話がどんどん広がる（N）。愛嬌があって、相手を楽しませる（F）。"),
 'three-stars': ("\"If there's no road, I'll make one\": she acts before she thinks (E, S, P), bold and unhesitating (T).",
                 "「道がないなら作る」と、考えるより先に動く（E・S・P）。大胆で迷わない（T）。"),
 'well': ("\"Let's think it through, slowly\": she sorts things out with logic (T) and likes thinking on her own (I).",
          "「ゆっくり考えよう」と理屈で整理する（T）。一人で静かに考えるのが好き（I）。"),
 'spirit': ("\"Let's just go and see\": she moves on the spot (P), cheerful and happiest with friends around (E).",
            "「とりあえず行ってみよう」とその場で動く（P）。陽気で、みんなといるのが好き（E）。"),
 'willow': ("\"Once I care, I care all the way\": she decides with her heart (F) and keeps her feelings close (I).",
            "「好きになったら、とことん」と気持ちで決める（F）。一途に想いを秘める（I）。"),
 'star': ("\"I'll shine in my own way\": she draws her own path (N, T), works hard toward her goal (J) and stays bright and upbeat (E).",
          "「わたしの光で」と自分で道を描く（N・T）。努力して目標へ向かい（J）、明るく前向き（E）。"),
 'drawn-bow': ("\"Everyone, follow me!\": a natural leader (E, J) who is generous and cares about her people (F).",
               "「みんな、ついてきて」と人を導く（E・J）。おおらかで、人を大事にする（F）。"),
 'wings': ("A free traveller (P) who feels the wind and the view (S) and trusts her own senses (F).",
           "身軽に旅をする自由さ（P）。風や景色を肌で感じ（S）、自分の感覚を大事にする（F）。"),
 'chariot': ("\"Let me introduce you two!\": she loves connecting people (E, F) and keeps the gathering running smoothly (J).",
             "人と人をつなぐのが好き（E・F）。人づきあい上手で、場を整える（J）。"),
 'horn': ("\"Life's more fun when we enjoy it together\": she lives in the moment (S, P), sunny and popular (E).",
          "「楽しんだもの勝ち」と今を楽しむ（S・P）。人気者で明るい（E）。"),
 'neck': ("\"Wrong is wrong\": she holds to her principles (T, J) and says so out loud (E).",
          "「おかしいことは、おかしい」と筋を通す（T・J）。思ったことを堂々と言う（E）。"),
 'root': ("\"Leave it to me!\": she helps with her own two hands (S) and sees every job through (J).",
          "「まかせて」と体を動かして支える（S）。粘り強く、きちんとやり遂げる（J）。"),
 'chamber': ("Gentle and unhurried (I), well-mannered and kind to everyone around her (F, J).",
             "おっとり控えめ（I）。育ちがよく、周りにやさしい（F・J）。"),
 'heart': ("\"I can tell what you're feeling\": she reads hearts (N, F) and keeps an air of mystery (I).",
           "「気持ち、分かるよ」と心を見抜く（N・F）。ミステリアスで、多くを語らない（I）。"),
 'tail': ("\"I'll finish what I started!\": a doer who runs on energy (S, P), always lively (E).",
          "「最後まで走りきる」と体で動く行動派（S・P）。元気いっぱい（E）。"),
 'winnowing-basket': ("\"I'll say it straight\": she argues honestly (T), fair and lively (E), with a fresh angle on things (N).",
                      "「はっきり言うね」と本音で議論する（T）。公平で活発（E）、新しい見方を出す（N）。"),
 'dipper': ("Quiet (I) and strong-willed, she wins without wavering (J). Proud and never swept away by emotion (T).",
            "物静かで（I）芯が強く、ぶれずに勝つ（J）。誇り高く、感情に流されない（T）。"),
 'maiden': ("\"Let me think three moves ahead\": a strategist (N, J) who reasons things out (T).",
            "「三手先まで読む」作戦家（N・J）。かしこく、理屈で考える（T）。"),
 'void': ("Dreamy and full of imagination (N), sensitive and true to her feelings (F).",
          "夢見がちで想像力が豊か（N）。繊細で、気持ちを大切にする（F）。"),
 'rooftop': ("She loves anything new (N), makes friends easily (E) and lights up at an adventure (P).",
             "新しいもの好きで（N）、社交的（E）。冒険にわくわくする（P）。"),
 'hall': ("\"Let's build something big!\": she dreams on a grand scale (N) and organises people to make it happen (T, J).",
          "「でっかいものを建てよう」と大きな目標を描く（N）。段取り上手で人を動かす（T・J）。"),
 'wall': ("The quiet support behind everyone: modest (I) and caring (F).",
          "縁の下の力持ち。控えめで（I）、面倒見がよい（F）。"),
 'stride': ("Noble and warm-hearted (F). \"Let's do it beautifully\": she leads others with grace (E, J).",
            "気高く、情に厚い（F）。「どうせなら美しく」と周りを導く（E・J）。"),
 'bond': ("Skilled with her hands and guided by her senses (S, P), she values harmony above all (F).",
          "手先が器用で、感覚を大事にする（S・P）。調和を大事にする（F）。"),
 'granary': ("\"I'll go my own way\": a lone wolf (I, P), dependable and able to handle anything alone (T).",
             "「わたしの道を行く」一匹狼（I・P）。たのもしく、一人で何でもこなす（T）。"),
}

# グループの一言 (英語, 日本語)
GROUP_DESC = {
 'NT': ("See the world through ideas and logic.", "アイデアと理屈で世界を見る人たち"),
 'NF': ("Led by feelings, ideals and the people they love.", "人の気持ちや理想を大切にする人たち"),
 'SJ': ("Keep promises, follow through and hold everyone together.", "約束や決まりを守り、周りを支える人たち"),
 'SP': ("Live in the moment and learn by doing.", "今この瞬間を楽しみ、体で動く人たち"),
}
