# tutcode-conqueror

TUT-Code による漢字入力の練習を支援するツールです。漢字ごとの正解率を記録し、苦手な漢字を使った練習素材を生成AIに作らせるためのプロンプトを出力します。

## 必要な環境

- Python 3.13 以上

リポジトリのルートで仮想環境を作成し、パッケージを編集可能モードでインストールします。

```console
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

## 基本的な使い方

次の流れで使用します。

1. 苦手な漢字を含むプロンプトを生成する
2. 生成AIにプロンプトを渡して、練習用の熟語を生成する
3. 生成された内容で入力練習を行う
4. 練習した文章と誤入力した漢字を使って記録を更新する

各コマンドは、`data/strokes.txt` を参照できるようにリポジトリのルートで実行してください。

### 練習用プロンプトを生成する

```console
python -m src.cli.generate_prompt
```

`data/strokes.txt` から正解率が10%以下の漢字を最大1,000字抽出し、それらの漢字だけを使った熟語を20語程度生成するよう依頼するプロンプトを標準出力へ表示します。表示されたプロンプトを生成AIへ渡し、入力練習の素材を作るために使用します。

このコマンドは練習記録を読み取るだけで、`data/strokes.txt` を変更しません。

### 練習結果を記録する

```console
printf '練習した文章' | python -m src.cli.update_stroke_record '誤入力した漢字'
```

標準入力から練習した文章を受け取り、コマンドライン引数に指定した漢字を誤答、それ以外の漢字を正答として記録します。たとえば「練」と「習」を誤入力した場合は、区切りを入れずに次のように指定します。

```console
printf '練習した文章' | python -m src.cli.update_stroke_record '練習'
```

誤入力がなかった場合は、空文字を指定します。

```console
printf '練習した文章' | python -m src.cli.update_stroke_record ''
```

更新時には、対象となった各漢字の更新前後の正解率が表示されます。

```text
練 50.00% x> 33.33%
文 75.00% o> 80.00%
```

- `o>` は正答、`x>` は誤答を表します。
- 同じ漢字が文章中に複数回現れても、1回の実行につき1回だけ記録されます。
- `data/strokes.txt` に登録されていない文字、ひらがな、記号などは無視されます。
- 指定した誤答漢字のうち、標準入力に含まれない文字は記録に影響しません。

このコマンドは `data/strokes.txt` を上書きします。必要に応じて、実行前にバックアップしてください。

```console
cp data/strokes.txt data/strokes.txt.bak
```

## データ

### `data/strokes.txt`

漢字ごとの練習記録です。各行は空白区切りで、次の6項目を保持します。

```text
漢字 正解率 TUT-Codeストローク 挑戦回数 正解回数 誤答回数
```

例:

```text
一 0.889 kf 9 8 1
```

記録の保存時には漢字順に並べ直され、正解率は小数点以下3桁で出力されます。

### `data/texts/`

番号付きの練習文章サンプルを格納しています。現在のCLIは、このディレクトリのファイルを自動では読み込みません。必要な文章を選び、`update_stroke_record` の標準入力へ渡してください。

```console
python -m src.cli.update_stroke_record '誤入力した漢字' < data/texts/00000.txt
```

## テスト

現在、このリポジトリには `test/` ディレクトリおよび自動テストはありません。テストを追加する場合は標準ライブラリの `unittest` を使用し、`test/` ディレクトリを作成したうえで次のコマンドを実行します。

```console
python -m unittest discover -s test -p 'test_*.py'
```

## ライセンス

このプロジェクトは MIT License の下で公開されています。詳しくは [`LICENSE`](LICENSE) を参照してください。
