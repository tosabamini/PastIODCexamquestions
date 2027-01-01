# ILDC・IODC レンズ設計問題　1985–2023

| 年 | 問題・光路図 | 課題 | CODE V 処方（SEQ） |
|---|---|---|---|
| 1985 | [The Reversible Lens](1985/) | 同じレンズを両方向から使い、どちらも倍率 −0.5 で結像させる | [位相板 10 枚](1985/reversible.seq) |
| 1990 | [Monochromatic Quartet](1990/README.md#monochromatic-quartet) | BK7 の球面レンズ 4 枚で F/3、半画角 15° のスポットを小さくする | [絞り間隔 0.01 mm](1990/quartet.seq)・[0.05 mm](1990/quartet-wide-gap.seq) |
| 1990 | [NonLens](1990/README.md#nonlens) | 厚さの合計が 100 mm のガラスを通して、入射した光線を元の直線上に戻す | [開口径 200 mm](1990/nonlens-200.seq)・[211.66 mm](1990/nonlens-211-66.seq) |
| 1994 | [Camera in a Can](1994/) | 1 億個のエアリーディスクを収めるカメラの体積を最小にする | [屈折率固定](1994/camera-design.seq)・[カタログ](1994/camera-catalog.seq) |
| 1998 | [The Solid Glass Lens](1998/) | 空気間隔のない接合レンズで直径 50 mm の像面を覆う | [80 枚](1998/cemented-80.seq)・[68 枚](1998/cemented-68.seq) |
| 2002 | [The Diffractive Simulator](2002/) | 回折レンズの焦点移動を屈折面だけで 15 波長にわたって再現する | [全 1,132 面](2002/full-system.seq)・[前半](2002/front.seq)・[後半](2002/rear.seq) |
| 2006 | [The Lens Shuffler](2006/) | 1 本のガラス円柱を切り分け、同じ焦点距離の 2 系を作る | 700 mm [A](2006/f700-a.seq)・[B](2006/f700-b.seq)　300 mm [A](2006/f300-a.seq)・[B](2006/f300-b.seq)　100 mm [A](2006/f100-a.seq)・[B](2006/f100-b.seq) |
| 2010 | [The Green Lens](2010/) | 曲率半径の絶対値を全ての球面でそろえ、口径と画角の積を最大にする | [口径 81 mm](2010/aperture-81.seq)・[80 mm](2010/aperture-80.seq)・[81 mm 固定屈折率](2010/aperture-81-fixed.seq) |
| 2014 | [The Cinderella Lens](2014/) | 直径 100 mm、厚さ 30 mm のガラス円柱 10 個から全レンズを切り出す | [48 枚](2014/48-elements.seq)・[49 枚](2014/49-elements.seq) |
| 2017 | [The Centennial Lens](2017/) | 2 個のボールレンズの縁に軸上周辺光線と最大画角の主光線を近づける | [52 枚](2017/centennial.seq) |
| 2021 | [The Down Under Lens](2021/) | 半径の符号を保ったまま面を逆順にしても結像させる | [屈折率固定](2021/down-under-fixed.seq)・[カタログ](2021/down-under-catalog.seq) |
| 2023 | [The Yin Yang Lens](2023/) | 550 nm で回折限界を保ち、同じ像面で 540 nm の波面収差を最大にする | [2 波長](2023/yin-yang.seq)・[550 nm](2023/yin-yang-550.seq)・[540 nm](2023/yin-yang-540.seq) |

[全年度の処方・図・測定値を一括ダウンロード（ZIP）](https://github.com/tosabamini/PastIODCexamquestions/archive/refs/heads/main.zip)

各年の問題文は出典に基づく日本語要約。掲載した処方は各課題に対して新たに設計したもので、数値は各ページに記した条件での計算値である。

SEQ は CODE V でレンズを読み込む際に現在の光学系を置き換える。編集中の処方は先に保存すること。2002 年の全系は使用した環境の面数上限を超えるため、[全系の計算方法](2002/README.md#処方と計算結果)を別に記した。
