def total_to_count():
    print("---合計金額から枚数---")
    gohyakuen = int(input("500円の合計："))
    hyakuen = int(input("100円の合計："))
    gojyuen = int(input("50円の合計："))
    jyuen = int(input("10円の合計："))
    goen = int(input("5円の合計："))
    ichien = int(input("1円の合計："))

    goukei_gohyakuen = gohyakuen/500
    goukei_hyakuen = hyakuen/100
    goukei_gojyuen = gojyuen/50
    goukei_jyuen = jyuen/10
    goukei_goen = goen/5
    goukei_ichien = ichien/1

    goukei = gohyakuen + hyakuen + gojyuen + jyuen + goen +ichien 

    print("---合計枚数---")
    print(f"500円:{int(goukei_gohyakuen)}枚")
    print(f'100円:{int(goukei_hyakuen)}枚')
    print(f'50円:{int(goukei_gojyuen)}枚')
    print(f'10円:{int(goukei_jyuen)}枚')
    print(f'5円:{int(goukei_goen)}枚')
    print(f'1円:{int(goukei_ichien)}枚')
    print(f'合計金額:{goukei}')

def count_to_total():
    print("---枚数から合計金額---")
    gohyakuen = int(input("500円の枚数："))
    hyakuen = int(input("100円の枚数："))
    gojyuen = int(input("50円の枚数："))
    jyuen = int(input("10円の枚数："))
    goen = int(input("5円の枚数："))
    ichien = int(input("1円の枚数："))

    goukei_gohyakuen = gohyakuen*500
    goukei_hyakuen = hyakuen*100
    goukei_gojyuen = gojyuen*50
    goukei_jyuen = jyuen*10
    goukei_goen = goen*5
    goukei_ichien = ichien*1

    goukei = goukei_gohyakuen + goukei_hyakuen + goukei_gojyuen + goukei_jyuen + goukei_goen +goukei_ichien 

    print("---合計金額---")
    print(f"500円:{int(goukei_gohyakuen)}円")
    print(f'100円:{int(goukei_hyakuen)}円')
    print(f'50円:{int(goukei_gojyuen)}円')
    print(f'10円:{int(goukei_jyuen)}円')
    print(f'5円:{int(goukei_goen)}円')
    print(f'1円:{int(goukei_ichien)}円')
    print(f'合計金額:{goukei}')

while True:
    whichone = str(input("1.\"合計金額から枚数\"/2.\"枚数から合計金額\"どちらかを選択してください>>"))
    if whichone == "合計金額から枚数"or whichone == "1":
        total_to_count()
        break
    elif whichone == "枚数から合計金額"or whichone == "2":
        count_to_total()
        break
