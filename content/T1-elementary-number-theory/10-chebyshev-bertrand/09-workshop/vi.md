---
title: Ba buổi tối bên bàn bếp
form: 2
quote: "Thoạt đầu họ trải lên tôi một con đường, sau đó là ba cái bát, rồi đến con mèo. Lúc mua, họ bảo tôi chỉ phải lo bữa sáng."
by: "Cái bàn bếp"
---

Cái bàn bếp nhà giáo sư Abel dài một mét sáu. Mỗi xentimét đặt một mốc thì con đường đi được đến mốc 160, còn nhà 163 đành đứng nhờ trên ghế.

"Thế còn thiếu bao nhiêu đường nữa ạ?" cô bé Alice hỏi.

"Vẫn thiếu đúng bằng lúc chưa trải," giáo sư nói, rồi dịch đĩa bơ sang một bên. Họ có chiếc đèn lồng, cái chén đong và cuộn giấy của bà Tullakarr, mỗi buổi tối dùng một thứ. Trang này kể lại những việc họ đã làm, để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: rót cho đèn lồng ít dầu hơn

Bạn cần một dải giấy dài, một cây bút và hai chiếc cúc áo. Cứ mỗi xentimét vẽ một mốc, và ở mỗi số nguyên tố vẽ một ngôi nhà nhỏ: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157. Ngôi nhà cuối cùng là 163, trên ghế.

Mỗi chiếc cúc là một người xách đèn lồng đi. Ở mốc $n$, đèn được rót dầu cho $n$ bước, và đến nhà nào cũng được rót lại. Alice lần nào cũng đi tới nhà xa nhất còn trong vùng sáng: từ 2 đến 3, 5, 7, 13, 23, 43, 83, và bước thứ tám thì cô đã ở trên ghế. Oliver thì đôi khi dừng sớm hơn, vì cậu ưng ngôi nhà số 11.

![Hình 1. Con đường trên bàn bếp và tám bước của Alice. Nhà 163 đứng trên ghế.](figs/01-vi.svg)

Dừng sớm có khi nào lại lợi không? Biết đâu chỗ ấy đi tiếp dễ hơn. Bạn hãy đẩy hai chiếc cúc cùng lúc, mỗi chiếc một bước, rồi nhìn xem. Ai đứng xa hơn thì đèn cũng soi xa hơn. Vì thế nhà nào mà bước tới Oliver đến được thì Alice cũng đến được, hoặc cô đang ở đó hay đã đi qua rồi. Cậu có thể đuổi kịp cô, nhưng không bao giờ vượt lên trước. Lần nào cũng chọn nhà xa nhất, không ai có cách đi nào tốt hơn.

Bây giờ hãy rót ít dầu đi. Cho đèn cháy đủ một nửa quãng đã đi thôi, hoặc một phần tư, hoặc một phần mười. Phần lẻ của một bước thì bỏ. Ở nhà 113, một phần mười là dầu cho mười một bước. Đèn tắt ở mốc 124, đúng chỗ Oliver từng đóng tấm biển, mà ngọn đèn kế tiếp thì ở tận mốc 127.

*Với mỗi mức dầu, hãy tìm ngôi nhà cuối cùng mà từ đó đèn tắt trước khi đến được nhà sau. Rồi xuất phát từ nhà ngay sau đó, đi qua mốc 1000 với số lần rót dầu ít nhất.*

::: {.play #last-light}
![Hình 2. Nhà 113 khi dầu chỉ đủ cho một phần mười quãng đã đi. Đèn sáng đến mốc 124, còn nhà 127 đứng trong bóng tối.](figs/02-vi.svg)

Làm trên giấy: lấy số nhà chia cho 2, cho 4 hoặc cho 10, làm tròn xuống, rồi đi từng ấy bước. Với một nửa số dầu, từ nhà 7 đèn cháy được 3 bước, đến mốc 10, mà nhà sau là 11. Với một phần tư, từ nhà 23 đèn cháy được 5 bước, đến mốc 28, mà nhà sau là 29. Để trả lời câu thứ nhất, dải giấy trên bàn đã đủ dài.
:::

Bạn đoán trước đã, rồi hãy xem bảng:

| Dầu đủ cho chừng này quãng đã đi | Các nhà mà từ đó đèn tắt giữa đường | Xuất phát từ nhà | Số lần rót để qua mốc 1000 |
|---|---|---:|---:|
| cả quãng | không có | 2 | 11 |
| một nửa | 3, 7 | 11 | 14 |
| một phần tư | 2, 3, 5, 7, 13, 23 | 29 | 19 |
| một phần mười | mười bốn nhà, nhà cuối là 113 | 127 | 25 |

Dầu chỉ còn một phần mười mà số lần rót mới hơn gấp đôi một chút. Những chỗ tối đều nằm gần đầu đường, nơi một phần mười quãng đã đi chỉ là vài bước chân.

Một chương trình đã dò tiếp đến mốc 1 000 000 và không gặp thêm chỗ nào như thế. Đó là đi dò chứ chưa phải chứng minh. Từ truyện 10.8 ta biết rằng với mức dầu nào trong bảng thì đến một lúc nào đó cũng hết những chỗ tối, vì thương của hai nhà liền nhau dần tới 1. Định lý ấy không cho biết lúc đó là ở mốc nào. Chỉ khi rót đủ cho cả quãng thì ta mới có một chứng minh trọn vẹn rằng không chỗ nào tối, chính là chứng minh bằng bức tường và những viên gạch.

### Thí nghiệm thứ hai: ba cái bát

Bạn cần ba cái bát, nước, và một chiếc cân nhà bếp cân được từng gam. Một chén là 200 gam nước. Ở bát thứ nhất, mọi mốc từ 2 trở đi đều rót, mốc $m$ rót $\frac1m$ chén. Ở bát thứ hai chỉ các nhà rót, ở bát thứ ba chỉ các số chính phương. Mỗi bát được mười lần rót.

| Lần rót | Mọi mốc | Các nhà | Số chính phương |
|---:|---|---|---|
| 1 | mốc 2: 100 g | nhà 2: 100 g | mốc 4: 50 g |
| 2 | mốc 3: 67 g | nhà 3: 67 g | mốc 9: 22 g |
| 3 | mốc 4: 50 g | nhà 5: 40 g | mốc 16: 12,5 g |
| 4 | mốc 5: 40 g | nhà 7: 29 g | mốc 25: 8 g |
| 5 | mốc 6: 33 g | nhà 11: 18 g | mốc 36: 6 g |
| 6 đến 10 | mốc 7 đến 11: 114 g | nhà 13 đến 29: 53 g | mốc 49 đến 121: 13 g |
| Cộng lại | 2,02 chén | 1,53 chén | 0,56 chén |

(Bát thứ hai của Oliver chỉ có 1,4 chén. Euclid khát nước.)

![Hình 3. Ba cái bát sau mười lần rót. Hai vạch là mức một chén và hai chén.](figs/03-vi.svg)

Bây giờ hãy nhìn ba cái bát và nói xem, nếu cứ rót mãi thì bát nào sẽ tràn. Nhìn thì không biết được. Ba mực nước chỉ là ba mực nước. Ta biết là nhờ truyện 10.6: bát thứ nhất không có mức chặn trên, bát thứ hai cũng không, còn bát thứ ba không bao giờ đầy nổi một chén. Một chương trình cộng đến một triệu số chính phương thì được 0,645 chén.

Hãy rót tiếp vào bát thứ hai một lúc nữa. Từ nhà 401 trở đi, mỗi lần rót chưa được nửa gam, và chiếc cân chỉ hiện số gam tròn sẽ hiện số 0. Hết nhà này đến nhà khác rót vào, mà lần nào cân cũng bảo chẳng có gì. Ai tin cân sẽ ghi rằng bát dừng lại ở mức hơn hai chén một chút. Đó là cái sai thật thà nhất của buổi tối. Với từng lần rót thì cân nói đúng, với tất cả các lần gộp lại thì cân nói sai.

### Thí nghiệm thứ ba: số nguyên tố bằng băng giấy

Bạn cần giấy, kéo và một cây thước có vạch milimét. Mỗi nhà đến mốc 30 được cắt cho một băng giấy. Băng của nhà $p$ dài $\log p$ xentimét. Đó là những quả cân ở truyện đầu tiên, và bây giờ ta cầm được chúng trong tay.

| Nhà | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Băng dài (cm) | 0,7 | 1,1 | 1,6 | 1,9 | 2,4 | 2,6 | 2,8 | 2,9 | 3,1 | 3,4 |

Xếp mười băng nối đuôi nhau dọc theo con đường. Chúng dài đến 22,6 xentimét, còn con đường đến mốc 30 thì dài 30. Bây giờ thêm một băng thứ hai của nhà 2 cho mốc 4, băng thứ ba cho mốc 8, băng thứ tư cho mốc 16, thêm hai băng của nhà 3 cho mốc 9 và mốc 27, và một băng của nhà 5 cho mốc 25. Được 28,5 xentimét.

![Hình 4. Dãy trên: mười ngôi nhà đến mốc 30. Dãy dưới: thêm các lũy thừa, tô màu cam. Cây thước chính là con đường.](figs/04-vi.svg)

Alice và Oliver làm như thế cho cả cái bàn. 37 ngôi nhà đến mốc 160 xếp thành một dãy dài 141,7 xentimét. Thêm 13 lũy thừa nữa thì được 156,7. Vậy các nhà, mỗi nhà mang quả cân của mình, dài gần bằng chính con đường. Cái nắp ở truyện 10.4 nói rằng dãy của các nhà không bao giờ dài quá $\log4$ lần con đường, ở đây là chừng 222 xentimét.

Rồi Oliver nghĩ ra một trò chơi. Nối các băng lại thì các số nhân với nhau, vì tổng các logarit là logarit của tích. Băng số 2 nối với băng số 5 dài 2,3 xentimét, và đó là giá của một chữ số 0. Cậu bèn xếp một dãy toàn băng số 2, một dãy toàn băng số 3, và muốn hai dãy dài bằng nhau. Nếu cắt thật chuẩn thì tám băng số 2 và năm băng số 3 lệch nhau nửa milimét. Mười chín băng số 2 và mười hai băng số 3 thì lệch chưa đến một phần bảy milimét, mảnh hơn cả nét bút chì của cậu.

![Hình 5. Tám băng số 2 trên năm băng số 3, và mười chín băng số 2 trên mười hai băng số 3. Cặp sau trông như bằng nhau, mà không phải.](figs/05-vi.svg)

"Bằng nhau rồi," Oliver nói và bỏ kéo xuống.

"Thế thì $2^{19}$ bằng $3^{12}$ à?" Alice hỏi. Nhưng số thứ nhất chẵn, số thứ hai lẻ. Hai số ấy là 524 288 và 531 441. Bất cứ hai dãy nào không gồm đúng những băng như nhau thì cũng thế: chúng không bao giờ dài bằng nhau, vì mỗi số chỉ có một cách phân tích ra thừa số nguyên tố. Cây thước không nhìn ra điều này. (Người lên dây đàn piano thì nghe ra. Mười hai quãng năm đúng chồng lên nhau không vừa khít bảy quãng tám, và khe hở nhỏ còn lại chính là khe hở giữa hai dãy băng giấy này.)

## Câu đố

1. Người thợ đá muốn khắc một cái cổng mà số $n!$ trên đó tận cùng bằng ít nhất 100 chữ số 0. Mốc $n$ nhỏ nhất là mốc nào? Và vì sao không cổng nào có đúng năm chữ số 0 ở cuối?
2. Bà Tullakarr chọn 20 trong 40 ngọn đèn. Trong các nhà 17, 19, 23, 29, 31 và 37, những nhà nào có mặt trong số cách chọn? Số ấy có mấy thừa số 2? Đừng tính con số ra.
3. Số $\binom{1000}{500}$ có chia hết cho 5 không? Có chia hết cho 7 không? Trong hệ cơ số 5, số 500 viết là $4000$, trong hệ cơ số 7 là $1313$.
4. Có người nhân tất cả các số nguyên tố đến 1000 và đưa cho bạn một kết quả có 700 chữ số. Không nhân lại, làm sao bạn biết là có chỗ sai?
5. Với $n\ge2$, tích $1\cdot2\cdot3\cdots n$ có khi nào là số chính phương không? Chiếc đèn lồng biết câu trả lời.
6. Hai mươi người khách mang số từ 1 đến 20. Hãy xếp họ thành mười cặp sao cho tổng của mỗi cặp là số nguyên tố. Số khách là số chẵn khác thì có xếp được không?
7. Số 10 001 là $10^4+1$. Trong các số nguyên tố dưới 100, chỉ những số nào có thể là ước của số ấy? Bạn cần mấy phép chia để phân tích xong?
8. Có cái bát thứ tư, chỉ những nhà trong dây 2, 3, 5, 7, 13, 23, 43 và tiếp nữa rót vào, trong đó mỗi nhà là nhà xa nhất còn trong vùng sáng của nhà trước. Rót mãi thì bát này có tràn không?
9. Từ $x$ đến $2x$ có khoảng bằng số nhà từ đầu đến $x$ không? Hãy nói rõ bạn hiểu chữ "khoảng" thế nào.

::: {.answers}
**Lời giải.**

1. Cần 100 thừa số 5. Đến mốc 400 có $80+16+3=99$, và mốc 405 mang đến thừa số tiếp theo: $81+16+3=100$. Vậy $n=405$. Đến mốc 24 có bốn thừa số 5, rồi mốc 25 mang đến hai thừa số cùng một lúc, nên từ bốn chữ số 0 nhảy thẳng lên sáu.
2. Những nhà ở giữa 20 và 40 đều có mặt, mỗi nhà một lần: 23, 29, 31 và 37. Hai nhà 17 và 19 ở giữa $\frac23\cdot20$ và 20, nên vắng mặt. Trong hệ cơ số 2, số 20 viết là $10100$. Cộng số ấy với chính nó thì có hai lần nhớ, vậy có hai thừa số 2. (Con số là 137 846 528 820.)
3. Trong hệ cơ số 5 ta cộng $4000+4000$. Có một lần nhớ, nên 5 là ước, đúng một lần. Trong hệ cơ số 7, phép cộng $1313+1313=2626$ không phải nhớ lần nào, nên số ấy không chia hết cho 7.
4. Tích nhỏ hơn $4^{1000}$, mà số này có 603 chữ số. (Tích đúng có 416 chữ số.)
5. Không. Gọi $m$ là một nửa của $n$, làm tròn xuống. Có một số nguyên tố $p$ với $m<p\le2m$, nên $p$ là một trong các thừa số. Số gấp đôi của $p$ ít nhất là $2m+2$, đã lớn hơn $n$. Vậy $p$ có trong tích đúng một lần. Còn trong một số chính phương thì số nguyên tố nào cũng có một số chẵn lần.
6. Lấy số nguyên tố 23, ngay sau 20. Các cặp là $3+20$, $4+19$, cứ thế đến $11+12$. Còn lại khách số 1 và số 2, mà $1+2=3$. Với mọi số khách chẵn $2n$ đều xếp được: theo định lý của chiếc đèn lồng, có một số nguyên tố $q$ giữa $2n$ và $4n$. Số này lẻ. Xếp $2n$ với $q-2n$, rồi người kế dưới với người kế trên, cho đến khi gặp nhau. Còn lại một số khách chẵn ít hơn, vẫn mang số từ 1 trở đi, và ta lại làm như cũ.
7. Nếu $p$ là ước của $10^4+1$ thì cô vũ công mang số 10 đến $-1$ sau bốn bước và về nhà sau tám bước. Vậy $p-1$ là bội của 8, và chỉ còn 17, 41, 73, 89, 97. Phép chia thứ ba thì được: $10\,001=73\cdot137$.
8. Không. Hai bước liền nhau của dây luôn đi quá chỗ gấp đôi, nếu không thì bước đầu đã chưa đến nhà xa nhất. Vậy mỗi lần rót chưa bằng một nửa lần rót cách đó hai nhà về trước. Các nhà 2, 5, 13 và tiếp nữa góp chưa đến $\frac12+\frac14+\frac18+\dots=1$, các nhà 3, 7, 23 và tiếp nữa góp chưa đến $\frac23$. Bát luôn ở dưới mức $\frac53$ chén. (Một chương trình tính được chừng 1,34.)
9. Có, nếu "khoảng" là dấu $\sim$. Theo định lý số nguyên tố, $\pi(2x)/\pi(x)$ dần tới 2, nên thương của hai nửa dần tới 1. Nhưng thương ấy còn kém 1 một chút suốt một quãng rất dài. Đến 500 000 có 41 538 nhà, từ đó đến một triệu có 36 960 nhà.
:::

## Sổ tay của cả chương

Buổi tối thứ ba, khi các băng giấy đã cất vào phong bì, Alice chép cả con đường lên một trang.

| Truyện | Câu hỏi | Ta viết gì | Kết quả ra sao | Cẩn thận |
|---|---|---|---|---|
| Những ngôi nhà có đèn | Đến mốc $x$ có bao nhiêu nhà? | $\pi(x)$, $\theta(x)$, $\psi(x)$ | Chừng $\log x$ mốc thì có một nhà | Một quãng trống chưa nói lên điều gì |
| Cái cổng | Trong $n!$ có mấy thừa số $p$? | $\lfloor\frac np\rfloor+\lfloor\frac n{p^2}\rfloor+\cdots$ | Một lần nhớ, một thừa số $p$ | Số 25 mang theo hai thừa số 5 |
| Số ở giữa | Số nào chứa sẵn các nhà? | $\binom{2n}n$ | Đủ mặt từ $n$ đến $2n$, vắng cả từ $\frac23n$ đến $n$ | Chỗ vắng cần có $n\ge3$ |
| Tờ đơn | Không quá nhiều, không quá ít? | Cái nắp $4^n$, và người khuân vác không mang quá $2n$ | Hai hàng rào quanh $x/\log x$ | Hàng rào chưa cho giới hạn |
| Chiếc đèn lồng | Có luôn gặp nhà kế tiếp không? | $n<p\le2n$ | Không có nhà thì bức tường thiếu gạch | Không cho biết nhà ở đâu |
| Cái bát | Bát có tràn không? | $\sum\frac1p>\log\log x-1$ | Không có mức chặn trên | Không ai kịp nhìn thấy |
| Bên trái đường | Có bên nào hết nhà không? | $4N-1$, $a^2+1$, $\Phi_n(a)$ | Vô số số nguyên tố chia dư 1 | Định lý Dirichlet mới chỉ tạm tin |
| Bữa tiệc | "Khoảng" nghĩa là gì? | $f\sim g$ | $\pi(x)\sim x/\log x$ | Hiệu vẫn có thể lớn dần |

::: {.verse}
**Ba buổi tối**

| Bàn ăn trải một con đường,
| Mỗi ô một mốc, đèn vương ánh vàng.
| Bát kia uống giọt dềnh dàng,
| Cân thì bảo hết, bát càng đòi thêm.
|
| Giấy dài ta cắt trong đêm,
| Nối đuôi nhau lại, nằm êm dọc bàn.
| Mèo leo lên giữa, ngủ tràn,
| Thế là đường hết, ta toan đi nằm.
|
| Ngoài kia chẳng có ai thăm,
| Nhà sau, nhà trước âm thầm nối nhau.
:::

## Cánh cửa tiếp theo

Ngày thứ tư, họ mang trả chiếc đèn lồng. Bà Tullakarr đi vắng. Trên cửa nhà bà có gắn một tấm thiệp, và trên thiệp là một con số có một trăm chữ số. Bên dưới bà viết: "Ở mốc này có nhà không? Tôi muốn biết trước khi vác thang ra đó."

![Hình 6. Tấm thiệp trên cửa.](figs/06-vi.svg)

Oliver bắt tay vào ngay. Số ấy lẻ, không chia hết cho 3, cũng không chia hết cho 5 hay cho 7. Alice tính xem cậu sẽ mất bao lâu. Muốn chắc chắn thì phải thử mọi số nguyên tố đến căn bậc hai, mà căn bậc hai có năm mươi chữ số. Một cái máy mỗi giây thử được một tỉ số nguyên tố cũng cần hơn $10^{31}$ năm.

"Mình có thể hỏi một cô vũ công," Alice nói. Nếu ở mốc $p$ có nhà thì vũ công nào mang một số không chia hết cho $p$ cũng về đến nhà sau $p-1$ bước. Vậy chỉ cần một cô chưa về đến nhà là biết ở đó không có nhà, dù chẳng tìm ra ước nào. Nhưng nếu cô nào cũng về đủ thì ta đã thấy một ngôi nhà, hay mới chỉ thấy những vũ công giỏi? Làm sao biết một số có một trăm chữ số là số nguyên tố, khi không ai thử nổi hết các ước?
