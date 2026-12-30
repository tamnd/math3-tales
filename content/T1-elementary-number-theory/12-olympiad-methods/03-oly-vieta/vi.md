---
title: Cú nhảy sang người song sinh nhỏ hơn
form: 2
quote: "Dẫn cũng được, theo cũng được, nhưng xin đừng làm cả hai bằng cùng một chân."
by: "Bà Lennadom, cô giáo dạy nhảy, nói với một học trò mới"
---

Tiếng vỗ tay vọng xuống từ chiếu nghỉ thứ ba, nơi bà Lennadom mở lớp dạy nhảy. Bà cao, lưng thẳng, và đếm nhịp thành tiếng cả khi chẳng có ai nhảy. Trong phòng của bà, con số của mỗi vũ công cũng là chiều cao của người ấy, đo bằng đốt ngón cái. Người số 30 đứng ngang thắt lưng Alice, người số 8 ngồi gọn trong một chiếc mũ, còn người số 2 sống trong bao diêm. Họ nhảy từng đôi, và không phải đôi nào cũng được vào.

Trên cánh cửa cuối phòng có ghi luật: *Hai vũ công* $a$ *và* $b$ *được vào nếu* $a^2+b^2$ *chia hết cho* $ab+1$. *Từ trước đến nay thương lúc nào cũng là số chính phương. Ai nói được vì sao thì ta mở.*

Đôi 30 và 8 vừa lướt qua. Oliver tính ngay trên cổ tay áo: $900+64=964$, rồi $30\cdot8+1=241$, và 964 chia 241 được đúng bốn. Bốn là hai nhân hai. Cậu bảo: "Ăn may thôi."

Có phải ăn may không? Nếu không phải, làm sao hai vũ công lại biết đến một số chính phương không ghi trên lưng ai cả?

![Hình 1. Đôi 30 và 8 trên sàn của chiếu nghỉ thứ ba. Chiều cao vẽ đúng tỉ lệ, tính bằng đốt ngón cái.](figs/01-vi.svg)

## Bốn trăm sáu mươi lăm đôi

Oliver định tìm một đôi phá được luật. Chỉ cần thương là 5 hay 6 thì cánh cửa kia phải sơn lại. Cậu thử mọi đôi có số đến 30. Không đếm lặp thì có 465 đôi, và gần như đôi nào cũng bị mời ra ngay. Chẳng hạn với 3 và 5 thì phải đem 34 chia cho 16.

![Hình 2. Mọi đôi có số đến 30. Chấm tròn nằm ở chỗ thương là số nguyên, thương ghi bên cạnh. Một đôi đọc theo hàng ngang hay hàng dọc trước cũng được, nên phần lớn các chấm xuất hiện hai lần.](figs/02-vi.svg)

Còn lại bốn đôi. Alice xin bà Lennadom thêm vài đôi lớn hơn rồi xếp tất cả vào một bảng.

| Đôi | 1, 1 | 2, 8 | 3, 27 | 8, 30 | 4, 64 | 30, 112 | 27, 240 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $a^2+b^2$ | 2 | 68 | 738 | 964 | 4112 | 13 444 | 58 329 |
| $ab+1$ | 2 | 17 | 82 | 241 | 257 | 3361 | 6481 |
| Thương | 1 | 4 | 9 | 4 | 16 | 4 | 9 |

Các thương là 1, 4, 9 và 16. Chưa thấy số 5, cũng chưa thấy số 6. Nhưng bảng không nói vì sao, và bảng không có cột cuối cùng. Biết đâu có một đôi cho thương 5 mà hai con số viết kín cả bức tường. Nhìn một đôi đứng yên thì không biết họ từ đâu tới. Vậy ta phải làm cho họ lên tiếng.

## Một người ở lại, một người đi

Bà Lennadom vỗ tay. "Số tám ở lại. Số ba mươi, cảm ơn. Còn ai nhảy được với số tám *mà thương không đổi?*"

Đó là một câu hỏi có ẩn số. Ta giữ 8, giữ thương 4, và gọi bạn nhảy là $z$. Theo luật, $z^2+64$ gấp bốn lần $8z+1$. Chuyển hết sang một vế:

$$z^2-32z+60=0$$

Đây là một phương trình bậc hai, và phương trình như thế có thể có hai nghiệm. Một nghiệm ta biết rồi, vì 30 vừa nhảy xong. Nghiệm kia không cần đến công thức dài. Gọi nghiệm ấy là $z'$, đọc là "z phẩy". Khi đó vế trái là tích $(z-30)(z-z')$. Nhân ra, ta thấy tổng hai nghiệm đứng trước $z$ kèm dấu trừ, còn tích hai nghiệm đứng ở cuối. Đó chính là hệ thức Viète. Ở đây trước $z$ là $-32$, nên tổng là 32 và nghiệm kia là 2. Tích cũng nói như vậy: $30\cdot2=60$.

![Hình 3. Đường cong của z² − 32z + 60. Nó cắt mức 0 ở hai chỗ cách đều điểm giữa là 16. Một chỗ là 30, chỗ kia là người song sinh của 30.](figs/03-vi.svg)

Hai nghiệm là hai người song sinh, cùng một phương trình sinh ra. Người song sinh của 30 là 2, thế là số 2 chui ra khỏi bao diêm và nhảy với số 8. Thương không đổi, vì ta đã cố định thương ngay từ đầu: $(4+64):17$ vẫn là 4.

![Hình 4. Số 8 ở lại trên sàn. Số 30 đi ra, người song sinh là số 2 bước vào, và thương vẫn là 4.](figs/04-vi.svg)

Đôi mới nhỏ hơn đôi cũ. Vậy ta làm lần nữa. Lần này số 2 ở lại, vì bây giờ 8 mới là người lớn hơn. Giữ 2 và tìm người song sinh của 8. Phương trình là $z^2+4=4(2z+1)$, tức là $z^2-8z=0$. Tổng hai nghiệm bằng 8, nên người song sinh của 8 là 0.

Chẳng có ai bước vào. Bà Lennadom dắt một chỗ trống ra sàn, cúi chào nó, và anh chàng số 2 bé tí nhảy với không ai cả. Bây giờ nhìn là đọc được thương, vì $2^2+0^2=4$ còn $2\cdot0+1=1$. Thương là $2^2$ chia cho 1. Số chính phương của ta đây rồi, và người vũ công còn lại mang trên lưng căn bậc hai của số ấy.

![Hình 5. Cầu thang của đôi 30 và 8. Mỗi bậc, số lớn hơn đổi chỗ cho người song sinh. Ở chân thang chỉ còn một người, nhảy với chỗ trống.](figs/05-vi.svg)

Đôi 27 và 240, với thương 9, cũng đi như thế: 240 đổi thành 3, rồi 27 đổi thành 0. Còn lại số 3, và $3^2=9$.

## Oliver đi ngược

"Đến lượt tớ," Oliver nói. Cậu lấy đôi 30 và 8 rồi mời số *nhỏ* đi ra. Giữ 30 thì tổng hai nghiệm là $4\cdot30=120$. Vậy người song sinh của 8 là 112, một quý ông phải khom lưng mới vào được. Thương vẫn là 4. Oliver khoái chí mời luôn số 30 ra. Số 418 bước vào, trán hất rơi cây đèn, quá nửa người nhô lên khỏi mái. Oliver mời nốt số 112 ra, và số 1560 ghé mắt nhìn xuống qua lỗ thủng, hỏi có phải lớp học ở đây không.

::: {.verse}
**Bạn nhảy cao hơn**

| Cậu cho anh thấp về nhà,
| Anh cao bước tới, khom ba bốn lần.
| Lại cho anh thấp dừng chân,
| Anh sau hất cả đèn trần xuống theo.
|
| Anh sau nữa chẳng phải trèo,
| Cúi qua cửa mái, nheo nheo mắt chào.
| Bà khen: "Cháu muốn lên cao
| Thì đi đúng lối, nóc nào cũng qua!"
:::

![Hình 6. Nếu đổi số nhỏ hơn lấy người song sinh thì vũ công ngày càng cao. Riêng đôi 1 và 1 không có bạn nhảy nào cao hơn. Phòng nhảy cao 200 đốt ngón cái.](figs/06-vi.svg)

Oliver không làm gì sai. Đôi nào của cậu cũng đúng luật. Cú nhảy đi lên được mà đi xuống cũng được, và trên đường đi lên từ 0 và 2 ta gặp 8, 30, 112, 418, 1560 rồi còn nữa, mỗi số là bạn nhảy của số đứng trước. Có một đôi không leo lên được là đôi 1 và 1, vì ở đó người song sinh của 1 là $1\cdot1-1=0$. Các đôi khác đều leo được. Nhưng chỉ đường đi xuống mới có chỗ tận cùng, và chính chỗ tận cùng ấy biết câu trả lời.

## Vì sao đôi nào cũng phải đi xuống

Hai cầu thang kết thúc đẹp vẫn chưa chứng minh được gì. Bây giờ ta lấy một đôi bất kỳ được phép vào, gọi số lớn là $x$, số nhỏ là $y$ (bằng nhau cũng được), và gọi thương là $k$. Luật nói rằng $x^2+y^2=k(xy+1)$. Giữ $y$ lại thì $x$ là một nghiệm của

$$z^2-ky\,z+(y^2-k)=0$$

Gọi người song sinh là $x'$, đọc là "x phẩy". Ta biết tổng, $x+x'=ky$, và biết tích, $x\,x'=y^2-k$. Bấy nhiêu đủ để trả lời ba câu hỏi.

**Người song sinh có là số nguyên không?** Có. Số ấy là $ky-x$, một số nguyên trừ một số nguyên. Không bao giờ có nửa vũ công bước vào.

**Có nhỏ hơn không?** Có. Tích $x\,x'$ bằng $y^2-k$, nên bé hơn $y^2$. Mà $x$ ít nhất bằng $y$. Nếu $x'$ cũng ít nhất bằng $y$ thì tích ít nhất phải là $y\cdot y=y^2$, và điều đó sai. Vậy $x'$ nhỏ hơn $y$, mà $y$ không lớn hơn $x$. Người song sinh là số nhỏ nhất trong ba số.

**Có tụt xuống dưới 0 được không?** Không. Đôi mới vẫn đúng luật, nên $x'^2+y^2=k(x'y+1)$. Vế trái lớn hơn 0. Nếu $x'$ bằng $-1$ hoặc nhỏ hơn thì $x'y+1$ bằng 0 hoặc nhỏ hơn, và vế phải cũng vậy.

Thế là người song sinh là số nguyên, không nhỏ hơn 0, và nhỏ hơn cả hai vũ công. Nếu số ấy khác 0 thì ta được một đôi cùng loại nhưng nhỏ hơn, và lại nhảy tiếp được. Số nguyên không thể giảm mãi mà không tụt xuống dưới 0. Đây là phép xuống thang vô hạn của một chương trước, nhiều sách gọi là lùi vô hạn, chỉ khác là ở đây cầu thang tự dừng, tại đôi $(m,0)$. Ở đó thương là $m^2:1$. Mà qua mỗi bậc thương vẫn giữ nguyên, nên ngay từ đầu thương đã là $m^2$.

Không có đôi nào cho thương 5, dù viết kín bức tường này hay bức tường nào khác. Cánh cửa mở ra, và bà Lennadom tự cho phép mình cúi chào một cái thật nhẹ.

## Dưới chân thang có gì

Muốn nhảy thì trong phương trình mỗi ẩn chỉ được có bậc cao nhất là hai, để nghiệm có người song sinh. Nhưng không phải cầu thang nào cũng kết thúc ở 0. Chân thang ra sao là tùy câu đố, và ta phải xuống tận nơi mà xem.

| Câu đố | Thương tìm được | Chân của các cầu thang |
|---|---|---|
| $(a^2+b^2):(ab+1)$ | số chính phương $m^2$ | $m$ và 0 |
| $(a^2+b^2+1):(ab)$ | chỉ có 3 | 1 và 1 |
| $(a^2+b^2):(ab-1)$ | chỉ có 5 | 1 và 2, hoặc 1 và 3 |

Ở hàng thứ ba, số chia chỉ đổi có một dấu mà số chính phương đã biến mất: với 1 và 2, thương là $5:1$. Ai đem đáp số của câu đố này gán cho câu đố khác thì sẽ bị mời ra khỏi phòng.

Cú nhảy không chỉ dùng để chứng minh. Đi từ chân thang lên, ta lập được danh sách các nghiệm. Năm 1880, Andrei Markov xét ba vũ công cùng lúc, $x^2+y^2+z^2=3xyz$. Giữ hai người thì người thứ ba có song sinh. Cứ thế một cái cây mọc lên từ 1, 1, 1. Người ta biết rằng mọi nghiệm nguyên dương đều nằm trên cây ấy, nhưng ở đây ta không chứng minh.

![Hình 7. Những bộ ba đầu tiên trên cây Markov. Đi từ trái sang phải, một số được đổi lấy người song sinh lớn hơn. Đi từ phải sang trái, số lớn nhất bị đổi, và đường nào cũng về 1, 1, 1.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ một đôi vũ công lạ đến số chính phương trong thương của họ.](figs/08-vi.svg)

::: {.verse}
**Đường đi xuống**

| Anh cao vừa bước ra ngoài,
| Song sinh thay chỗ, kém vài gang tay.
| Số nguyên cứ xuống thế này,
| Sớm hay muộn cũng một ngày tới nơi.
|
| Cuối cùng một bóng chơi vơi
| Cúi chào chỗ trống, trả lời: lặng thinh.
| Số mình nhân với số mình,
| Thương là số ấy, hiện hình chính phương.
:::

Sau cánh cửa đang mở, có ai đó đóng đinh lên tường. "Mỗi năm một gương mặt mới," một giọng nói cất lên, kèm theo một nhát búa. "Không năm nào thiếu!" Alice nghĩ đến các vũ công của Oliver, người sau cao hơn người trước, nên ai cũng mới. Nhưng mới vì to hơn thì dễ. Liệu có danh sách nào mà mỗi con số đều mang đến một *số nguyên tố* chưa từng có mặt không?

## Bí mật toán học

> **Nghiệm song sinh.** Nếu phương trình $z^2-sz+q=0$ có hai nghiệm $x$ và $x'$ thì
>
> $$x+x'=s\qquad\text{và}\qquad x\,x'=q$$
>
> Nếu $s$ và $x$ là số nguyên thì $x'=s-x$ cũng là số nguyên. Bước đi từ $x$ sang $x'$ gọi là **bước nhảy Viète**.
>
> **Câu đố năm 1988.** Nếu $a$ và $b$ là số nguyên dương và $\dfrac{a^2+b^2}{ab+1}$ là số nguyên $k$ thì $k$ là số chính phương.
>
> **Phép xuống thang.** Với $x\ge y>0$ và $x^2+y^2=k(xy+1)$, nghiệm song sinh $x'=ky-x$ thỏa mãn $0\le x'<y$, và đôi $(y,x')$ có cùng thương $k$. Sau hữu hạn bước nhảy ta được đôi $(m,0)$, và $k=m^2$.

Cách đọc ký hiệu: $x'$ đọc là "x phẩy", chỉ là tên của nghiệm thứ hai. Hai đẳng thức về tổng và tích là hệ thức Viète, đặt theo tên François Viète, viết theo tiếng Latin là Vieta. Muốn có chúng, ta nhân $(z-x)(z-x')$ ra rồi so với phương trình.

Đọc ngược lên, phép xuống thang cho mọi đôi có thương $m^2$. Với $m=1$ chỉ có đôi 1 và 1. Với $m\ge2$, đó là những đôi đứng cạnh nhau trong dãy $0,\ m,\ m^3,\ \dots$, trong đó mỗi số bằng $m^2$ lần số đứng ngay trước, trừ đi số đứng trước nữa. Với $m=2$ ta được 0, 2, 8, 30, 112, 418, 1560.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nghiệm song sinh | Một người ở lại, một người đi | Từ nghiệm cũ tìm ra nghiệm mới |
| Tổng của hai nghiệm | Điểm giữa của đường cong | Thấy nghiệm song sinh là số nguyên |
| Tích của hai nghiệm | 30 nhân 2 bằng 60 | Thấy nghiệm song sinh nhỏ hơn |
| Phép xuống thang | Cầu thang phải có chỗ hết | Đưa câu hỏi về một trường hợp bé tí |
| Chỗ trống | Một vũ công cúi chào không ai cả | Đọc đáp số ở chân thang |
| Đường đi lên | Số 1560 nhìn xuống từ trên mái | Lập danh sách mọi nghiệm |

## Thử nghĩ xem

1. Bắt đầu với đôi 125 và 5. Thương là bao nhiêu? Hãy đi xuống một bậc và đi lên một bậc.
2. Bộ ba 1, 5, 13 thỏa mãn $x^2+y^2+z^2=3xyz$. Đổi số 5 lấy người song sinh của 5. Ta được gì?
3. Oliver tìm được một đôi có $a=b$. Đó có thể là số nào, và thương là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Tổng hai bình phương là 15 650 và số chia là 626, nên thương là 25. Đi xuống: người song sinh của 125 là $25\cdot5-125=0$, chân thang là 5 và 0. Đi lên: người song sinh của 5 là $25\cdot125-5=3120$. 2. Người song sinh của 5 là $3\cdot1\cdot13-5=34$, và ta được 1, 13, 34. 3. Chỉ có 1 và 1, với thương 1. Phương trình lúc này là $2a^2=k(a^2+1)$. Thương nhỏ hơn 2, nên $k=1$ và $a^2=1$.
:::

## Ghi chú lịch sử

**Bài số sáu năm 1988.** Câu đố trên cửa là bài cuối cùng của kỳ thi Olympic Toán học Quốc tế ở Canberra. Năm ấy có 268 thí sinh từ 49 nước. Bài này đáng bảy điểm, nhưng trung bình mỗi người được 0,63 điểm: 189 người không được điểm nào, còn 11 người được trọn bảy điểm. Arthur Engel kể rằng trong sáu thành viên của ban thử đề ở Úc, không ai giải được bài này. Lời giải chỉ dài nửa trang. Điều khó là nghĩ ra rằng một nghiệm có thể có người song sinh.

*Nguồn: Trang chính thức của Olympic Toán học Quốc tế, kết quả và đề thi năm 1988; A. Engel, "Problem-Solving Strategies", 1998.*

**Những bộ ba của Markov.** Andrei Markov viết luận văn thạc sĩ năm 1880 ở Saint Petersburg. Luận văn bàn về những biểu thức như $ax^2+bxy+cy^2$, và phương trình có ba bình phương thuộc về công trình ấy. Các số trong nghiệm của nó, 1, 2, 5, 13, 29, 34 và tiếp nữa, mang tên ông. Năm 1913, Georg Frobenius phỏng đoán rằng mỗi số như thế chỉ là số lớn nhất của một bộ ba duy nhất. Người ta đã so 1 046 858 số đầu tiên thuộc loại này mà không gặp ngoại lệ nào. Tính đến tháng 12 năm 2026, chưa có chứng minh nào cho mọi bộ ba được công nhận. Leo cây chỉ là nhảy sang người song sinh, hết lần này đến lần khác, vậy mà câu hỏi ấy vẫn chưa có lời đáp.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Andrei Andreyevich Markov", MacTutor History of Mathematics; E. W. Weisstein, "Markov Number", MathWorld; OEIS, dãy A002559.*
