---
title: Đội lính không chịu để đếm
form: 2
quote: "Ai vắng mặt thì bước lên một bước!"
by: "Viên đội trưởng, tối nào cũng vậy"
---

Đợi cho họ đói đã, bà trưởng bưu điện nghĩ bụng, rồi đếm ngay bên nồi súp. Tối thứ Sáu, khi đội lính đến thì trời đã tối mịt. Bà đứng ở cửa bếp, tay cầm muôi, và bắt đầu đếm.

::: {.verse}
**Đếm lính**

| Bà giơ muôi đếm một,
| Có anh hô sáu mươi.
| Bà vừa đếm đến bốn,
| Cả đội đã bật cười.
|
| Người này chui xuống bếp,
| Người kia lẻn ra vườn.
| Mặt anh nào cũng thật,
| Mà đếm mãi không tường.
|
| Lần đầu ra bốn chục,
| Lần sau được mười ba.
| Lần thứ ba bà đếm,
| Cong mất chiếc muôi bà.
:::

Đó là lệ cũ của đội. Kẻ địch mà biết có bao nhiêu lính là đã biết quá nhiều, cho nên ai cũng góp sức phá cho hỏng việc đếm. Chỉ có một điều chắc chắn. Trên gác mái có 105 chiếc giường, còn lại từ thời xe ngựa chở thư nghỉ đêm ở đây. Mỗi người lính đã ném mũ lên một chiếc giường làm chỗ của mình, và vẫn còn giường trống. Vậy số lính ít hơn 105.

Nhưng bát súp không phải là chiếc giường. Múc thừa thì Chủ nhật chẳng còn gì ăn, múc thiếu thì trong nhà có một người vừa đói vừa đeo gươm.

## Ngọn đèn soi thấy gì

Ngoài bí mật ấy, đội lính còn tự hào về một thứ nữa, thậm chí tự hào hơn: hàng ngũ của mình. Chỉ cần hô "Hàng ba!" là trong nháy mắt họ đã đứng thành từng hàng ba người. Sân tối. Ngọn đèn cạnh cửa chỉ soi tới hàng cuối cùng, là hàng không phải lúc nào cũng đủ người.

Xếp hàng ba, hàng cuối có 2 người. Xếp hàng năm, hàng cuối có 3. Rồi viên đội trưởng cho xếp hàng bảy, vì trông đẹp mắt, và hàng cuối có 2.

![Hình 1. Ngọn đèn soi thấy gì. Có bao nhiêu hàng đủ người đứng trong bóng tối thì không ai biết.](figs/01-vi.svg)

| Mỗi hàng | Hàng cuối còn | Số lính có thể là |
|---:|---:|---|
| 3 | 2 | 2, 5, 8, 11, 14, ... |
| 5 | 3 | 3, 8, 13, 18, 23, ... |
| 7 | 2 | 2, 9, 16, 23, 30, ... |

Oliver chỉ mới nhìn hai dòng đầu. Cậu thấy số 8 có ở cả hai dòng nên định bày ra tám cái bát. Tính thế không sai. Tám người lính xếp hàng ba thì dư 2, xếp hàng năm thì dư 3. Nhưng nghe tiếng ngoài sân thì phải nhiều hơn mười sáu chiếc ủng.

Cô bé Alice muốn biết còn những số nào cũng cho hai hàng cuối như vậy. Cô làm như mọi khi, bắt đầu từ những số nhỏ nhất.

## Mười lăm ô cho mười lăm số

Cô kẻ một cái bảng. Mỗi dòng ứng với một số dư khi xếp hàng ba, mỗi cột ứng với một số dư khi xếp hàng năm. Tất cả có $3\cdot5=15$ ô. Rồi cô viết từng số, từ 0 trở đi, vào ô của số ấy. Số 0 có hai số dư là 0 và 0, số 1 có 1 và 1. Số 3 chia cho 3 dư 0, chia cho 5 dư 3. Cứ thế, mỗi lần xuống một dòng và sang phải một cột, ra khỏi mép bên này thì vào lại từ mép bên kia.

![Hình 2. Các số từ 0 đến 14, xếp theo hai số dư. Mỗi ô nhận một số.](figs/02-vi.svg)

Viết đến 14 thì mọi ô đều đầy. Không ô nào trống, không ô nào có hai số. Có phải may không? Giả sử có hai số cùng ngồi một ô. Khi ấy hai số có cùng số dư khi chia cho 3, nên hiệu của chúng chia hết cho 3 (truyện 9.4). Cũng thế, hiệu ấy chia hết cho 5. Mà số nào trong công thức có cả 3 và 5 thì là bội của 15 (truyện 9.3). Nhưng hai số từ 0 đến 14 hơn kém nhau nhiều nhất là 14, và bội của 15 không quá 14 thì chỉ có 0. Vậy hai số ấy là một, và không ô nào nhận hai số. Mười lăm số ngồi vào mười lăm ô, không ô nào hai số, thì cũng không ô nào trống.

Đó chính là ý nghĩ về sáu lá thư hồi sáng. Chẳng cần nhìn vào từng ô.

Từ 15 trở đi thì lượt mới bắt đầu. Vậy số 8 chung ô với 23, 38, 53, 68, 83 và 98, cứ cách nhau 15. Đó là bảy số nhỏ hơn 105, và cả bảy đều cho hai hàng cuối như nhau. Ngoài sân là số nào trong bảy số ấy?

## Hàng thứ ba quyết định

Vẫn còn lần xếp hàng bảy. Alice đem chia bảy số ấy cho 7.

![Hình 3. Bảy số hợp với hai lần xếp hàng đầu. Chia cho 7, mỗi số có một số dư khác.](figs/03-vi.svg)

Bảy số, bảy số dư khác nhau. Lần này cũng không phải là may. Nếu hai số trong đó có cùng số dư khi chia cho 7 thì hiệu của chúng chia hết cho 3, cho 5 và cho 7, tức là bội của 105, mà các số ấy đều nhỏ hơn 105. Chỉ một số trong bảy số dư 2. Đó là 23.

Thế là bà trưởng bưu điện bày ra 23 cái bát. Bà đặt bát lên chiếc bàn dài, chẳng nói lời nào. Đội lính ngồi xuống, không thừa bát, cũng không thừa người. Viên đội trưởng, cũng là một trong 23 người ấy, nhìn những cái bát rất lâu. Nào có ai chỉ tay vào lính của ông đâu. Ông hỏi xin công thức, và ông muốn nói công thức nấu súp.

Giáo sư Abel biết tên của điều vừa xảy ra. Câu hỏi này rất xưa và đến từ Trung Hoa, nên người ta gọi là **định lý thặng dư Trung Hoa**. "Thặng dư" nghĩa là số dư. Nếu các cỡ hàng đôi một không có ước chung nào ngoài 1, thì các hàng cuối xác định số người, miễn là số ấy nhỏ hơn tích của các cỡ hàng. Và các hàng cuối chọn thế nào cũng có một số ứng với chúng. Phải có mấy chữ "nhỏ hơn tích". Một đội 128 người cũng cho ba hàng cuối y như 23 người. Không có những chiếc giường kia thì ta chưa thể chắc chắn.

## Con số được ghép nên

Sang năm đội lính lại đến, có thể đông hơn, có thể ít hơn. Bà trưởng bưu điện chẳng muốn kẻ một cái bảng 105 ô. Bà hỏi có tính được số lính ngay từ ba hàng cuối không.

Muốn vậy, cần có một số mà chỉ phép chia cho 3 mới nhận ra. Số ấy chia cho 3 dư 1, còn chia cho 5 và cho 7 thì chẳng dư gì. Chẳng dư gì ở hai chỗ ấy thì phải là bội của 35. Bản thân 35 chia cho 3 dư 2. Hai lần 35 là 70, và 70 dư 1. Cũng cách ấy, ta tìm được một số cho phép chia cho 5 và một số cho phép chia cho 7.

| Số | Chia cho 3 dư | Chia cho 5 dư | Chia cho 7 dư |
|---:|---:|---:|---:|
| 70 | 1 | 0 | 0 |
| 21 | 0 | 1 | 0 |
| 15 | 0 | 0 | 1 |

Bây giờ thì ghép. Chia cho 3 cần dư 2, ta lấy hai lần 70. Chia cho 5 cần dư 3, ta lấy ba lần 21. Chia cho 7 cần dư 2, ta lấy hai lần 15. Không số nào làm phiền số nào, vì ở chỗ không cần đến mình, mỗi số chẳng để lại gì.

$$2\cdot70+3\cdot21+2\cdot15=140+63+30=233.$$

Số này cho đúng ba hàng cuối, nhưng gác mái không chứa nổi. Ta có thể bớt đi 105 mà không hàng cuối nào thay đổi, vì 105 là bội của 3, của 5 và của 7. Vậy 233 thành 128, và 128 thành 23.

![Hình 4. Số 233 gồm ba phần. Bớt 105 hai lần thì còn 23.](figs/04-vi.svg)

Từ hôm ấy, trên tường bếp có một dòng phấn: 70, 21, 15, rồi bớt 105.

## Hàng bốn và hàng sáu

Oliver thích hàng dài hơn, vì như thế viên đội trưởng đỡ phải hô nhiều. Hàng bốn và hàng sáu, bảng có $4\cdot6=24$ ô. Cậu thử tìm một đội mà xếp hàng bốn thì dư 1, xếp hàng sáu thì dư 2. Cậu không tìm ra. Không có đội nào như thế cả. Số chia cho 4 dư 1 là số lẻ, còn số chia cho 6 dư 2 là số chẵn.

![Hình 5. Hàng bốn và hàng sáu. Một nửa trong 24 ô bỏ trống, còn trong mỗi ô kia có hai số gặp nhau.](figs/05-vi.svg)

Còn một chỗ hỏng nữa. Số 1 và số 13 đều chia cho 4 dư 1 và chia cho 6 dư 1. Hiệu của chúng là 12, mà 12 chia hết cho cả 4 và 6. Bước đi từ "chia hết cho 4 và chia hết cho 6" đến "chia hết cho 24" là bước sai. Thừa số 2 nằm trong cả hai số đã bị đếm hai lần. Vậy hai cỡ hàng ấy có một phần cùng hỏi một câu, đó là số người chẵn hay lẻ. Số 3 và số 5 thì chẳng có gì chung, nên không câu nào bị hỏi hai lần.

## Ba đồng hồ nhỏ thay cho một đồng hồ lớn

Cũng có thể nói thế này. Đồng hồ 105 giờ là một thứ khổng lồ, không bức tường nào treo nổi. Nhưng ai có ba đồng hồ nhỏ, loại 3 giờ, 5 giờ và 7 giờ, thì cũng biết được từng ấy điều. Mỗi giờ của đồng hồ lớn là một vị trí của ba kim nhỏ, và mỗi vị trí của ba kim nhỏ ứng với một giờ của đồng hồ lớn.

![Hình 6. Giờ 23 trên đồng hồ 105 giờ cũng là 2, 3 và 2 trên ba đồng hồ nhỏ.](figs/06-vi.svg)

Điều ấy dùng được theo cả hai chiều. Nếu trên mỗi đồng hồ nhỏ hai số đều đứng cùng một giờ, thì trên đồng hồ lớn hai số cũng đứng cùng một giờ. Muốn xem đồng hồ lớn, ta có thể xem lần lượt từng đồng hồ nhỏ.

## Con đường đã đi

![Hình 7. Điều gì dựa vào điều gì. Mọi thứ khác đều dựa vào việc không ô nào nhận hai số.](figs/07-vi.svg)

::: {.verse}
**Ba câu hỏi nhỏ**

| Hàng năm, hàng bảy, hàng ba,
|     Mỗi lần hàng cuối đếm ra mấy người.
| Bảy mươi, hai mốt, xin mời,
|     Mười lăm cũng tới, nhân rồi cộng thêm.
|
| Tổng mà quá lớn thì xem,
|     Trăm linh năm bớt, còn đem chia bàn.
| Hàng tư, hàng sáu xin can,
|     Một câu chẵn lẻ hỏi tràn hai phen.
:::

Mặt trời vừa mọc, một chiếc xe chở đến một cái hộp sắt, 23 người lính tuốt gươm đi quanh. Viên đội trưởng mở hộp trước mắt mọi người. Trong hộp là một tấm bảng để treo lên tường bưu điện, chữ to đến mức đứng ngoài phố cũng đọc được. Trên bảng có hai số 3233 và 17, bên dưới là mấy chữ "Ai cũng đóng được". Chưa bao giờ nhiều gươm đến thế canh giữ một thứ mà ai cũng được phép đọc. Hai con số thì đóng được cái gì?

## Bí mật toán học

> **Định lý thặng dư Trung Hoa.** Cho các số nguyên $m\ge1$ và $n\ge1$ với $\gcd(m,n)=1$. Với mọi số nguyên $a$ và $b$, trong các số $0,1,\dots,mn-1$ tồn tại duy nhất một số $x$ sao cho
>
> $$x\equiv a\pmod m\quad\text{và}\quad x\equiv b\pmod n.$$
>
> Mọi nghiệm là các số đồng dư với $x$ ấy modulo $mn$. Với nhiều hơn hai modulo, điều này vẫn đúng nếu chúng đôi một nguyên tố cùng nhau.

Hai điều kiện phải đọc cùng nhau: cùng một số $x$ thỏa mãn cả hai. Số đứng sau chữ "mod" gọi là modulo.

**Không ô nào hai số.** Nếu $x$ và $y$ đều là nghiệm thì $m\mid x-y$ và $n\mid x-y$. Vì $\gcd(m,n)=1$ nên $mn\mid x-y$. Trong các số $0,\dots,mn-1$, điều đó chỉ xảy ra khi $x=y$.

**Ô nào cũng đầy.** Có $mn$ số và $mn$ cặp số dư, mà không cặp nào xuất hiện hai lần. Vậy cặp nào cũng xuất hiện.

**Cách dựng nghiệm.** Đẳng thức Bézout (Chương 8) cho các số nguyên $u$ và $v$ với $um+vn=1$. Số $vn$ dư $1$ theo modulo $m$ và dư $0$ theo modulo $n$, còn $um$ thì ngược lại. Vậy $x=a\cdot vn+b\cdot um$ là một nghiệm. Với $m=3$ và $n=5$ ta có $2\cdot5-3\cdot3=1$. Từ đó được hai số $10$ và $-9\equiv6$, và $2\cdot10+3\cdot6=38\equiv8\pmod{15}$.

**Những giờ có nghịch đảo.** Một số nguyên tố cùng nhau với $mn$ khi và chỉ khi số ấy nguyên tố cùng nhau với $m$ và với $n$. Trong bảng, đó là các ô nằm ở một số dòng và một số cột nhất định. Vậy $\varphi(mn)=\varphi(m)\cdot\varphi(n)$ khi $\gcd(m,n)=1$. Với hai số nguyên tố khác nhau $p$ và $q$, ta được $\varphi(pq)=(p-1)(q-1)$.

**Một lời cảnh báo.** Nếu $\gcd(m,n)>1$ thì có thể vô nghiệm, như với $x\equiv1\pmod4$ và $x\equiv2\pmod6$. Nếu có nghiệm thì nghiệm chỉ xác định theo modulo bội chung nhỏ nhất của $m$ và $n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Các số dư xác định một số | Những hàng cuối dưới ánh đèn | Biết số lượng mà không cần đếm |
| Không ô nào hai số | 15 số trong 15 ô | Lý do vì sao có một số và chỉ một |
| Số mà chỉ một cỡ hàng nhận ra | 70, 21 và 15 trên tường bếp | Dựng nghiệm |
| Ước chung làm hỏng việc | Những ô trống khi xếp hàng bốn, hàng sáu | Biết khi nào được dùng định lý |
| Đồng hồ nhỏ thay đồng hồ lớn | 2, 3, 2 thay cho 23 | Tách một câu hỏi khó thành những câu dễ hơn |

## Thử nghĩ xem

1. Một đội chưa đến 20 người, xếp hàng bốn thì dư 1, xếp hàng năm thì dư 2. Đội có bao nhiêu người?
2. Một bà bán trứng có một giỏ trứng. Lấy ra từng hai quả, từng ba, từng bốn, từng năm hay từng sáu quả thì bao giờ cũng còn lại một quả. Lấy từng bảy quả thì vừa hết. Giỏ có ít nhất bao nhiêu quả?
3. Trong bảng các số từ 0 đến 14, số nào có nghịch đảo trên đồng hồ 15 giờ? Các số ấy nằm ở đâu trong bảng?

::: {.answers}
**Lời giải.** 1. Các số chia cho 5 dư 2 là 2, 7, 12 và 17. Trong đó chỉ có 17 chia cho 4 dư 1. 2. Bớt đi một quả thì số trứng là bội của 2, 3, 4, 5 và 6, tức là bội của 60. Ta tìm bội của 7 trong các số 1, 61, 121, 181, 241, 301. Số đầu tiên là $301=43\cdot7$. 3. Đó là các số không chia hết cho 3 và cũng không chia hết cho 5: 1, 2, 4, 7, 8, 11, 13 và 14. Chúng lấp đầy những ô không nằm ở dòng 0 và không nằm ở cột 0. Có $2\cdot4=8$ ô như thế.
:::

## Ghi chú lịch sử

**Câu hỏi xưa nhất thuộc loại này.** Khoảng 1600 năm trước, ở Trung Hoa có một người tên là Tôn Tử viết một cuốn sách. Ngoài cuốn sách ấy, người ta chẳng biết gì về ông. Bài toán 26 trong chương thứ ba nói về một số đồ vật chưa biết là bao nhiêu. Đếm từng ba thì dư 2, đếm từng năm thì dư 3, đếm từng bảy thì dư 2. Tôn Tử cho đáp số 23, và cho cả quy tắc với 70, 21 và 15. Ông dặn: nếu tổng từ 106 trở lên thì bớt đi 105. Đó chính là dòng phấn trên tường bếp.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Sun Zi", MacTutor History of Mathematics Archive.*
