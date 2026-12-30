---
title: Ước nguyên tố nhỏ nhất làm lộ hết
form: 2
quote: "Làm gì có cái gọi là bánh nguyên. Chỉ có những miếng chưa biết mình là miếng thôi."
by: "Bà Domgrun, đầu bếp, trong bữa sáng"
---

Có những câu đố mà đồ nghề nào trong hộp cũng chịu. Dân vùng Đồi Chuông cất chúng trong tháp đồng hồ, mỗi chiếu nghỉ của cầu thang một câu, và mỗi câu là một ổ khóa. Trên đỉnh tháp treo dây của cả mười hai quả chuông. Cầu thang bắt đầu từ gian bếp của bà Domgrun, ngay sau đống bao bột. Bà Domgrun hễ thấy thứ gì là phải chia ra mới yên. Tờ báo sáng bà cắt làm tám rồi mới đọc. Tấm thảm cầu thang bà cũng cắt nốt, thành ra bậc nào bây giờ cũng có một mẩu thảm riêng.

Trên cánh cửa sau đống bột gắn một tấm biển đồng với mấy vòng số xoay được. Phía trên khắc mấy hàng chữ:

*Hãy xoay cho ra số khách, từ hai người trở lên. Lấy một viên bột, cứ mỗi khách thì cho bột nở gấp đôi một lần. Biếu mèo một chiếc bánh. Còn lại đem chia đều cho khách, không được thừa chiếc nào.*

"Tưởng gì, làm bánh thôi mà," Oliver nói. "Bác muốn mời bao nhiêu khách ạ?"

"Bao nhiêu cũng được," bà Domgrun đáp. "Bác thử từ hồi mới cưới đến giờ rồi."

Phải mời bao nhiêu khách thì ổ khóa mới chịu mở?

## Công thức làm bánh có phần cho mèo

Thử làm cho ba người. Một viên bột nở thành hai, rồi bốn, rồi tám, vì có ba khách nên gấp đôi ba lần. Một chiếc biếu mèo Euclid. Trên bàn còn bảy chiếc. Mỗi khách được hai chiếc, và thừa ra một.

![Hình 1. Công thức cho ba khách. Sau ba lần gấp đôi có 8 chiếc bánh, mèo lấy 1, còn 7 chiếc không chia đều cho 3 được.](figs/01-vi.svg)

Với $n$ khách, ta nhân $n$ số 2 với nhau, viết là $2^n$, rồi bớt đi một. Ổ khóa muốn hỏi: có khi nào $2^n-1$ chia hết cho $n$ không?

| Số khách | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Số bánh đem chia | 3 | 7 | 15 | 31 | 63 | 127 | 255 | 511 | 1023 |
| Còn thừa | 1 | 1 | 3 | 1 | 3 | 1 | 7 | 7 | 3 |

Hàng cuối có một điều lạ. Khi số khách là 2, 3, 5 hay 7, bánh thừa đúng một chiếc. Đó là những số nguyên tố, tức là những số chỉ chia hết cho 1 và cho chính mình. Với các số khách kia thì thừa nhiều hơn. Còn số $0$ thì chẳng thấy đâu.

Oliver không nản. Cậu bảo số lớn có nhiều ước hơn số nhỏ, cứ đi xa thêm thế nào cũng gặp số $0$. Cậu muốn thử bằng bánh thật. Mười một khách, cậu nướng 2047 chiếc. Mười hai khách, cậu nướng 4095 chiếc, xếp kín các giá rồi thì xếp vào ngăn kéo, vào thùng than, vào cả chiếc mũ dự phòng của bà Domgrun. Chia xong vẫn thừa ba chiếc. Mèo Euclid cứ mỗi lần thử được một chiếc bánh, tính đến lúc ấy là mười một chiếc, nên chú hết lòng ủng hộ việc thử tiếp.

::: {.verse}
**Phần của mèo**

| Thêm một người khách tới,
| Bột lại nở gấp đôi.
| Biếu cho mèo một chiếc,
| Chỉ một chiếc mà thôi.
|
| Mười người ngồi chia bánh,
| Thừa ra ba chiếc này.
| Mười hai người chia lại,
| Vẫn ba chiếc, lạ thay!
|
| Khách ngồi ăn bánh lẻ,
| Trăng đã lên từ lâu.
| Riêng mèo nằm liếm mép:
| Chia cho một, lẻ đâu!
:::

Hỏng mười một lần vẫn chưa giải thích được gì. Chưa ai thử mời ba mươi lăm khách, mà cũng chẳng ai định thử, vì phải nướng 34 359 738 367 chiếc bánh. Nếu có lý do thì phải tìm cách nào không cần đến lò nướng.

## Đi vòng trên mặt số

Alice lấy mười lăm khách ra xét mà không hề tính số bánh. Cô bé xếp khách vào năm bàn, mỗi bàn ba người. Nếu mười lăm người chia được đống bánh mà không thừa, thì số bánh là bội của 15, nên cũng là bội của 3. Vậy một mình số 3 cũng đủ sức cấm cả bữa tiệc, mà hỏi số 3 thì dễ.

Cô vẽ một mặt số có ba chỗ 0, 1, 2. Ở đây chỉ kể phần dư khi chia cho 3. Lúc đầu bột đứng ở 1. Gấp đôi thì sang 2. Gấp đôi nữa thành 4, tức là đi hết một vòng rồi thêm 1, nên lại về 1. Sau đó bột cứ sang 2 rồi về 1 mãi. Mèo lấy đi một chiếc, cho nên số 3 thấy không thừa khi và chỉ khi bột đang đứng ở 1. Điều ấy xảy ra sau 2, 4, 6 lần gấp đôi, nói chung là sau một số chẵn lần. Mười lăm là số lẻ. Bữa tiệc mười lăm người bị cấm, và chẳng ai cần biết là đáng lẽ phải nướng 32 767 chiếc bánh.

![Hình 2. Bột gấp đôi đi trên ba mặt số. Muốn về lại 1, trên mặt số 3 phải đi 2 bước, trên mặt số 5 đi 4 bước, trên mặt số 7 đi 3 bước.](figs/02-vi.svg)

Trên mặt số 5, bột đi qua 1, 2, 4, 3 rồi về nhà sau bốn bước. Trên mặt số 7, bột đi qua 1, 2, 4 rồi về nhà sau ba bước, không hề ghé 3, 5 và 6. Số bước từ lúc xuất phát cho đến khi lần đầu trở về 1 gọi là **cấp** của 2 modulo 7. "Modulo 7" nghĩa là chỉ kể số dư khi chia cho 7. Cấp ở đây không phải cấp trên cấp dưới gì cả, chỉ là độ dài của một vòng đi.

Đã về 1 một lần thì mọi chuyện lặp lại từ đầu. Vì thế bột đứng ở 1 sau những số bước là bội của cấp, ngoài ra không còn lúc nào khác.

![Hình 3. Bước nào bột về đến 1 thì đèn sáng. Hãy đọc dọc các cột 15, 21 và 35.](figs/03-vi.svg)

Ở cột 15, đèn của số 3 tắt, nên 15 khách không chia được. Ở cột 35, đèn của số 5 tắt, vì 35 không phải bội của 4. Biết thế là đỡ tốn bao nhiêu bột.

Những vòng đi này còn một điều nữa, và chính điều ấy sắp làm nên chuyện.

| Số nguyên tố $p$ | 3 | 5 | 7 | 11 | 13 | 17 | 31 | 73 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cấp của 2 modulo $p$ | 2 | 4 | 3 | 10 | 12 | 8 | 5 | 9 |

Cấp bao giờ cũng nhỏ hơn số nguyên tố. Mặt số $p$ có $p$ chỗ. Bột không bao giờ rơi vào chỗ $0$, vì một tích toàn số 2 không thể là bội của một số nguyên tố lẻ. Vậy bột ghé được nhiều nhất $p-1$ chỗ. Bột cũng không thể quay về giữa đường rồi đi vòng mãi ở đó. Muốn thế thì phải có hai chỗ khác nhau mà gấp đôi lên lại vào cùng một chỗ. Trên mặt số 7, các chỗ từ 0 đến 6 gấp đôi lên thành 0, 2, 4, 6, 1, 3 và 5, không chỗ nào trùng chỗ nào. Mặt số của số nguyên tố lẻ nào cũng vậy. Giả sử có hai chỗ gấp đôi lên thì trùng nhau. Khi đó $p$ là ước của hai lần hiệu hai chỗ ấy. Vì $p$ lẻ nên $p$ là ước của hiệu. Nhưng hiệu nhỏ hơn $p$: vô lý. Cho nên vòng đi chỉ có thể khép lại ở đúng nơi xuất phát là 1, sau nhiều nhất $p-1$ bước.

## Ước nguyên tố nhỏ nhất

Bây giờ hãy mời hẳn 77 khách. Số bánh là một số có 24 chữ số. Ta không cần đến chữ số nào. Vì $77=7\cdot11$, ước nguyên tố nhỏ nhất của 77 là 7, và ta chỉ cần hỏi số 7.

Nếu 77 khách chia được bánh thì số bánh là bội của 7. Khi ấy, trên mặt số 7, sau 77 bước bột phải đứng ở 1, nghĩa là cấp là ước của 77. Số 77 có những ước nào? Chỉ có 1, 7, 11 và 77. Nhưng cấp lại nhỏ hơn 7. Rốt cuộc chỉ còn số 1.

![Hình 4. Cấp phải là ước của 77 và phải nhỏ hơn 7. Chỉ số 1 đạt cả hai điều.](figs/04-vi.svg)

Cấp bằng 1 nghĩa là chỉ gấp đôi một lần bột đã về lại 1, tức là 2 với 1 phải là cùng một chỗ. Trên mặt số 7 thì không phải vậy. Bữa tiệc không chia được bánh.

Trong lập luận ấy không có gì là của riêng số 77. Lấy một số khách $n$ bất kỳ, lớn hơn 1, và cứ cho là họ chia được bánh. Số bánh $2^n-1$ là số lẻ, nên $n$ cũng lẻ. Gọi $p$ là ước nguyên tố nhỏ nhất của $n$.

1. Số bánh là bội của $n$, nên cũng là bội của $p$. Sau $n$ bước, trên mặt số $p$, bột đứng ở 1, vậy cấp là ước của $n$.
2. Cấp nhỏ hơn $p$.
3. Mọi ước của $n$, trừ số 1, đều có một ước nguyên tố, và số nguyên tố ấy cũng là ước của $n$, nên không thể nhỏ hơn $p$. Vì thế $n$ không có ước nào nằm giữa 1 và $p$, và cấp bằng 1.
4. Cấp bằng 1 nghĩa là $2$ và $1$ cùng một chỗ trên mặt số $p$. Khi ấy $p$ là ước của $2-1=1$, mà không số nguyên tố nào làm được việc đó.

Vậy là không có số khách nào như thế, dù tìm trong các số hai chữ số hay trong các số một triệu chữ số. Alice và Oliver bật cười. Một con số có đồ sộ, có ra vẻ thông thái đến đâu thì ước nguyên tố nhỏ nhất của nó cũng làm lộ hết.

Vì sao phải là số nhỏ nhất? Với 21 khách, số 3 phản đối, nhưng hãy nhìn đèn của số 7 trong Hình 3. Ở cột 21 đèn ấy sáng, vì vòng của 7 dài ba bước mà 21 là bội của 3. Đúng thế thật: $2^{21}-1=2\,097\,151$ bằng $7\cdot299\,593$. Với một ước nguyên tố lớn hơn, vòng đi có thể dài đúng bằng một ước khác, nhỏ hơn, của $n$. Còn với ước nguyên tố nhỏ nhất thì bên dưới chỉ có số 1.

Trên các vòng số của ổ khóa, sau số 9 còn một ký hiệu nữa, một nét gạch ngang nhỏ mà Oliver cứ tưởng là vết bẩn. Alice xoay tất cả các vòng về nét gạch ấy. Nó có nghĩa là "không có số nào", và cánh cửa mở ra.

## Nếu bột nở nhanh hơn

Bà Domgrun còn một thứ bột khác, mỗi lần nở không gấp đôi mà gấp bốn. Bà dùng bột ấy làm bánh cho ba người. Ba lần gấp bốn là 64, mèo lấy một, mỗi khách được 21 chiếc, không thừa chiếc nào.

Thế còn phép chứng minh thì sao? Vẫn chạy như cũ cho đến bước cuối. Lần này, cấp bằng 1 nghĩa là 4 và 1 cùng một chỗ trên mặt số $p$, tức $p$ là ước của $4-1=3$. Điều này có thể xảy ra, khi $p=3$. Vậy phép chứng minh không cấm bữa tiệc nữa, mà mách cho ta phải tìm khách ở đâu.

| Bột nở mỗi lần | Bớt đi một | Ước nguyên tố nhỏ nhất của $n$ phải là | Một bữa tiệc chia được |
|---:|---:|---|---|
| gấp 2 | 1 | không có số nào | không có |
| gấp 3 | 2 | 2 | 2 khách, 8 chiếc bánh |
| gấp 4 | 3 | 3 | 3 khách, 63 chiếc bánh |
| gấp 5 | 4 | 2 | 2 khách, 24 chiếc bánh |
| gấp 6 | 5 | 5 | 5 khách, 7775 chiếc bánh |

Số 2 đặc biệt vì một lẽ rất giản dị: trong các số nguyên dương, chỉ có số 1 là không có ước nguyên tố nào. Cũng xin để ý chữ "phải". Với bột gấp bốn, số 15 có ước nguyên tố nhỏ nhất là 3, đúng như yêu cầu, vậy mà vẫn thừa ba chiếc bánh. Đó là điều kiện cần chứ chưa đủ.

Còn nếu mèo không lấy bánh mà lại góp thêm một chiếc? Khi ấy ba khách chia nhau $2^3+1=9$ chiếc, chín khách chia nhau $2^9+1=513$ chiếc, đều không thừa. Phép chứng minh vẫn chỉ ra được ước nguyên tố nhỏ nhất. Số bánh $2^n+1$ là số lẻ, nên $n$ lẻ và ước nguyên tố nhỏ nhất $p$ của nó ít nhất là 3. Sau $n$ bước, bột đứng ngay trước chỗ $0$ một chỗ. Ta gọi chỗ ấy là $-1$. Sau $2n$ bước, bột đứng ở $(-1)\cdot(-1)=1$. Vậy cấp là ước của $2n$ và nhỏ hơn $p$. Dưới $p$, số $2n$ chỉ có hai ước là 1 và 2, vì dưới $p$ bản thân $n$ chỉ có ước 1. Cấp không thể bằng 1, vì trên mặt số $p$, 2 và 1 là hai chỗ khác nhau. Vậy cấp bằng 2. Khi ấy $2^2$ và $1$ cùng một chỗ, $p$ là ước của $3$, và ước nguyên tố nhỏ nhất là 3.

## Chỉ thử một lần

Độ dài của vòng đi còn giúp ta phân tích một số ra thừa số. $2^{11}-1=2047$ có phải số nguyên tố không? Căn bậc hai của số này lớn hơn 45 một chút, nên thường thì phải thử lần lượt mọi số nguyên tố cho đến 45.

Hãy hỏi vòng đi trước đã. Nếu 2047 có ước nguyên tố $p$ thì cấp của 2 là ước của 11. Vì 11 là số nguyên tố nên cấp là 1 hoặc 11. Cấp không phải 1, vậy cấp là 11. Mà ở Chương 1 ta đã thấy: trên mặt số của một số nguyên tố $p$, đi $p-1$ bước thì luôn về 1. Đó là định lý Fermat nhỏ. Vậy 11 là ước của $p-1$, tức $p$ hơn một bội của 11 đúng một đơn vị.

![Hình 5. Các số đến 45. Chỉ 12, 23, 34 và 45 là hơn một bội của 11 một đơn vị, và trong bốn số ấy chỉ có 23 là số nguyên tố.](figs/05-vi.svg)

Chỉ còn một số phải thử, và quả nhiên $23\cdot89=2047$. Nhanh được như thế là nhờ 11 là số nguyên tố. Với $2^{10}-1$, cấp còn có thể là 2 hoặc 5, và ta sẽ phải thử nhiều hơn.

## Con đường đã đi

![Hình 6. Từ một con số khổng lồ đến ước nguyên tố nhỏ nhất của nó.](figs/06-vi.svg)

Ăn xong mẻ bánh thử cuối cùng thì đã khuya. Alice viết mấy câu này lên một chiếc túi giấy:

::: {.verse}
**Hỏi ước nguyên tố bé nhất**

| Có con số trăm chữ
| Khoác áo choàng đến khoe:
| "Bánh tôi chia vừa khéo!"
| Ta cười, rồi lắng nghe.
|
| Chẳng cần đem ra tính,
| Ta gọi một ước thôi:
| Ước nguyên tố bé nhất.
| Ước thưa: "Vòng của tôi
|
| Ngắn hơn cả mặt số,
| Lại là ước của ông.
| Dưới tôi chỉ còn một,
| Một bước mà về? Không!"
|
| Con số nghe, đỏ mặt,
| Chuồn thẳng ra cửa sau,
| Đánh rơi trăm chữ số
| Lăn lóc đuổi theo nhau.
:::

Sau cánh cửa, cầu thang dẫn lên chiếu nghỉ thứ hai. Từ trên ấy vọng xuống một giọng đếm chậm rãi: một số ba, hai số ba, ba số ba. Alice nhớ đến con mèo góp thêm bánh. Ba khách thì có 9 chiếc, chín khách thì có 513 chiếc, và hình như trong những đống bánh ấy, thừa số 3 cứ nhiều dần lên. Với một số lớn đến mức không viết ra nổi, làm sao biết trong đó có mấy thừa số 3?

## Bí mật toán học

> **Cấp.** Cho $p$ là số nguyên tố và không là ước của $a$. Cấp $d=\operatorname{ord}_p(a)$ là số nguyên dương $d$ nhỏ nhất sao cho $a^d\equiv1\pmod p$.
>
> **Khi nào về 1.** $a^n\equiv1\pmod p$ khi và chỉ khi $d\mid n$. Nói riêng, $d\mid p-1$, nên $d<p$.
>
> **Định lý.** Cho $n>1$ là ước của $a^n-1$, và $p$ là ước nguyên tố nhỏ nhất của $n$. Khi đó $p\mid a-1$.
>
> **Hệ quả.** Không có $n>1$ nào là ước của $2^n-1$.
>
> **Ước nguyên tố.** Nếu $q$ là số nguyên tố và số nguyên tố $p$ là ước của $2^q-1$, thì $p\equiv1\pmod q$.

Cách đọc ký hiệu: $d\mid n$ nghĩa là $d$ là ước của $n$, hay $n$ chia hết cho $d$. Dòng $a^d\equiv1\pmod p$, đọc là "$a^d$ đồng dư với $1$ modulo $p$", nói rằng $a^d$ và $1$ cùng một chỗ trên mặt số $p$, tức hiệu của chúng chia hết cho $p$. $\operatorname{ord}_p(a)$ là tên của một con số duy nhất, độ dài vòng đi của $a$.

Vì sao chỉ sau các bội của $d$ mới về 1? Hãy tách $n$ bước thành những vòng trọn $d$ bước và một phần dư ít hơn $d$ bước. Các vòng trọn không làm thay đổi gì. Vậy riêng phần dư cũng đưa về 1, mà $d$ là lần về đầu tiên, nên phần dư phải bằng $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ước của số khách | Mười lăm khách ngồi thành bàn ba người | Một số nguyên tố nhỏ cấm được cả một số lớn |
| Cấp | Vòng đi trên mặt số, từ 1 về lại 1 | Biết khi nào lũy thừa dư 1 |
| Bội của cấp | Những ngọn đèn sáng cách đều | Đọc ngay được một số mũ rất lớn |
| Ước nguyên tố nhỏ nhất | Dưới số ấy, $n$ chỉ còn ước 1 | Chứng tỏ không có đáp số |
| Cơ số bớt đi một | Bảng các loại bột nở nhanh | Biết ước nguyên tố nhỏ nhất có thể là số nào |
| Ước nguyên tố của $2^{11}-1$ | Một số nguyên tố giữa 45 số | Phân tích ra thừa số mà ít phải thử |

## Thử nghĩ xem

1. Theo công thức đầu tiên, 91 khách có chia được bánh không? Hãy chỉ ra ước nguyên tố nhỏ nhất, độ dài vòng đi của số ấy và lý do.
2. Bà Domgrun dùng loại bột nở gấp ba. Có thể mời một số lẻ khách, từ ba người trở lên, mà bánh chia không thừa không?
3. Căn bậc hai của $2^{13}-1=8191$ lớn hơn 90 một chút. Nếu dùng vòng đi, bạn phải thử những số nguyên tố nào?

::: {.answers}
**Lời giải.** 1. Không. $91=7\cdot13$ nên ước nguyên tố nhỏ nhất là 7. Vòng đi của 7 dài ba bước, mà 91 không phải bội của 3. 2. Không. Ước nguyên tố nhỏ nhất của $n$ phải là ước của $3-1=2$, tức là 2, mà số lẻ thì không có ước 2. 3. Mỗi ước nguyên tố hơn một bội của 13 đúng một đơn vị. Đến 90 có 14, 27, 40, 53, 66 và 79, trong đó chỉ 53 và 79 là số nguyên tố. Cả hai đều không phải ước của 8191, vậy 8191 là số nguyên tố.
:::

## Ghi chú lịch sử

**Một niềm tin dai dẳng.** Bộ sách của Dickson về lịch sử lý thuyết số kể rằng rất nhiều tác giả thời đầu tin $2^p-1$ là số nguyên tố với mọi số nguyên tố lẻ $p$. Khởi đầu quả là thuận lợi: 7, 31 và 127 đều là số nguyên tố. Năm 1536, Hudalricus Regius chỉ ra rằng $2^{11}-1=2047$ bằng $23\cdot89$. Ông cũng tách $2^9-1=511$ thành $7\cdot73$. Cả hai thừa số của 2047 đều hơn một bội của 11 đúng một đơn vị, vì bắt buộc phải thế. Đi vòng trên mặt số, ta chỉ cần thử một lần là thấy điều mà niềm tin kia đã bỏ sót.

*Nguồn: L. E. Dickson, "History of the Theory of Numbers", tập I, 1919, lời nói đầu và chương I; trang PrimePages, "Mersenne Primes: History, Theorems and Lists".*

**Con số 641.** Trong một bài viết năm 1732, Leonhard Euler báo tin rằng $2^{32}+1=4\,294\,967\,297$ không phải số nguyên tố, vì 641 là ước của nó. Bài viết không hé lộ ông tìm ra bằng cách nào. Trong một bài sau đó, ông nghiên cứu xem những số như vậy có thể có ước nào, rồi dùng kết quả ấy để chứng tỏ lại điều này. Với vòng đi của ta thì thấy ngay vì sao không phải tìm lâu. Cấp của 2 phải là 64, nên mỗi ước nguyên tố hơn một bội của 64 đúng một đơn vị. Các số nguyên tố như thế là 193, 257, 449, 577 và 641. Đến lần thử thứ năm thì trúng.

*Nguồn: The Euler Archive, trang về E26 và E134, "Theoremata circa divisores numerorum".*
