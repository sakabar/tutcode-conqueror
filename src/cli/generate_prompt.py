import sys
from src.stroke_manager import StrokeManager

def main():
    db_path = 'data/strokes.txt'
    stroke_manager = StrokeManager()
    stroke_manager.load_from_file(db_path)

    # poor_kanjis = stroke_manager.get_poor_kanjis(1000, min_challenge_count=2, acc_limit=0.7)
    poor_kanjis = stroke_manager.get_poor_kanjis(1000, min_challenge_count=0, acc_limit=0.1)

    # prompt = f"""
    # 以下の漢字を含めつつ、100字程度の文章を生成してください。
    # できるだけ漢字の割合が多くなるようにしてください。
    # {poor_kanjis}
    # """


    # prompt = f"""
    # 以下の漢字だけを極力使いつつ、100字程度の文章を生成してください。
    # {poor_kanjis}
    # """

    # prompt = f"""
    # 以下の漢字だけを極力使いつつ、漢字の熟語を10ペア程度生成してください。熟語を勝手に創作することはせず、用例が豊富に存在する熟語だけにしてください。
    # {poor_kanjis}
    # """

    prompt = f"""
    以下の漢字だけを使いながら、漢字の熟語を20語程度生成してください。

    【制約】
    * 熟語を勝手に創作することはしないでください
    * 用例が豊富に存在する熟語だけにしてください。
    * 出力中で1度使った漢字は再び出現させないようにしてください

    【使用可能な漢字】
    {poor_kanjis}
    """

    # prompt = f"""
    # 以下の漢字だけを極力使いつつ、100字程度の文章を生成してください。
    # {poor_kanjis}
    # """

    print(prompt)

    return 0

if __name__ == '__main__':
    sys.exit(main())
