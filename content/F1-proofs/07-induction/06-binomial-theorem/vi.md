---
title: Tam giác trên chiếu nghỉ
form: 2
quote: "Thảm mà nhỏ quá thì gọi là tấm chùi chân. Tấm chùi chân mà nhỏ quá thì là lỗi của khách."
by: "Biển treo ở cửa hàng thảm dưới thung lũng"
---

Cá mòi thì có một con, mà phiến đá để đặt con cá lên thì có năm.

Oliver còn nợ Euclid một chuyện. Từ sau vụ ngọn đèn tối, con mèo đi ngang qua cậu như người ta đi ngang qua cái ghế. Tối nào Euclid cũng đi xuống tam giác đá trên chiếu nghỉ lớn: từ phiến đá duy nhất trên đỉnh xuống một trong hai phiến ở dưới, rồi một trong ba phiến, mỗi lần rẽ trái hoặc rẽ phải, cho đến khi ngồi lên một trong năm phiến của hàng số $4$. Ta đếm các hàng từ số $0$. Oliver nghĩ: ở đó phải có một con cá mòi đợi sẵn.

![Hình 1. Các phiến đá trên chiếu nghỉ, từ hàng 0 đến hàng 4. Từ mỗi phiến, Euclid đi xuống bên trái hoặc bên phải.](figs/01-vi.svg)

Nhưng đặt lên phiến nào? "Năm phiến thì phiến nào cũng thế thôi," Oliver nói, rồi đặt con cá lên phiến ngoài cùng bên trái, vì cậu đang ngồi ở đó. *Còn bạn, bạn sẽ chọn phiến nào?*

Ông giữ đèn đã ngắm con mèo suốt mười sáu buổi tối và ghi lại từng đường đi. Không có hai đường nào giống nhau. Sau mười sáu đường thì không còn đường nào mới, vì có bốn lần rẽ, mỗi lần có hai khả năng, mà $2\cdot2\cdot2\cdot2=16$.

| Phiến số | Số lần rẽ phải | Các đường đi, T là trái, P là phải | Có mấy đường |
|---|---:|---|---:|
| $0$ | $0$ | TTTT | $1$ |
| $1$ | $1$ | PTTT, TPTT, TTPT, TTTP | $4$ |
| $2$ | $2$ | PPTT, PTPT, PTTP, TPPT, TPTP, TTPP | $6$ |
| $3$ | $3$ | TPPP, PTPP, PPTP, PPPT | $4$ |
| $4$ | $4$ | PPPP | $1$ |

Chỉ cần biết số lần rẽ phải là biết Euclid đến phiến nào. Rẽ phải lúc trước hay lúc sau thì vẫn đến chỗ ấy, nhưng là đi một đường khác. Vậy chỉ có một đường dẫn đến đầu bên trái, còn đến phiến ở giữa thì có sáu. Những số đếm đường đi này gọi là **hệ số nhị thức**, còn vì sao có tên ấy thì đến chỗ mấy dấu ngoặc ở dưới ta sẽ biết. Số ứng với phiến $k$ ở hàng $n$ được viết là $\binom nk$ và đọc là "tổ hợp chập $k$ của $n$". Ở trường, bạn có thể gặp cách viết $C_n^k$. Như vậy $\binom42=6$. Các phiến trong một hàng cũng đếm từ số $0$. Oliver chuyển con cá mòi sang phiến ở giữa.

## Lần rẽ cuối cùng

Đến hàng số $10$ có $2^{10}=1024$ đường. Chẳng ai muốn kê ra hết, kể cả ông giữ đèn.

"Ngay trước đó thì Euclid ở đâu?" giáo sư Abel hỏi, rồi không nói gì thêm.

Hãy xem phiến ở giữa hàng số $4$. Euclid đến đó từ phiến trên chếch về bên trái, hoặc từ phiến trên chếch về bên phải. Mỗi phiến ấy có ba đường dẫn đến, và từ mỗi phiến ấy chỉ có một lần rẽ đưa vào giữa. Vậy là $3+3=6$. Ở ngoài rìa thì phía trên chỉ có một phiến, nên ở đó số đường vẫn là $1$.

![Hình 2. Phiến ở giữa hàng 4 nhận ba đường của phiến trên bên trái và ba đường của phiến trên bên phải.](figs/02-vi.svg)

Đây lại là bước cuối ở mục 7.5. Quy tắc này làm ra mỗi hàng từ hàng ngay trên, và hàng đầu tiên chỉ có một số $1$. *Trước khi xem hình tiếp theo, bạn hãy tìm hàng đứng sau hàng $1,4,6,4,1$.*

![Hình 3. Số đường đến mỗi phiến đá, từ hàng 0 đến hàng 6. Mỗi số ở bên trong là tổng của hai số ở trên, như số 6 màu cam là tổng của hai số 3 màu xanh.](figs/03-vi.svg)

Nhìn một lúc thì thấy thêm nhiều điều, và điều nào cũng giải thích được bằng đường đi của con mèo.

Tam giác nhìn từ hai bên giống hệt nhau, vì mỗi đường có một đường đối xứng, trái đổi thành phải và phải đổi thành trái. Tổng của mỗi hàng gấp đôi hàng trước, $1,2,4,8,16$, vì đường nào cũng đi tiếp được theo hai lối. Và trong mỗi hàng, trừ hàng đầu tiên, số đường có số lần rẽ phải chẵn bằng số đường có số lần rẽ phải lẻ: ở hàng số $4$ ta có $1+6+1=4+4$. Lý do nằm ở lần rẽ cuối. Đổi lần rẽ ấy sang phía kia thì mỗi đường chẵn thành một đường lẻ, và mỗi đường lẻ thành một đường chẵn.

::: {.verse}
**Mười sáu buổi tối**

| Mỗi đêm một ngả mà thôi,
| Đường này, đường khác, chẳng đôi nào trùng.
| Sáu đêm phiến giữa ung dung,
| Bốn đêm mỗi phiến đứng cùng hai bên.
| Hai đầu mỗi phía một đêm,
| Đủ mười sáu tối, lại thêm một vòng.
:::

## Hai tấm thảm

Những con số ấy còn xuất hiện lần thứ hai, mà mọi chuyện bắt đầu từ một đơn đặt hàng sai. Ban ngày Euclid ở trong bếp của ông giữ đèn. Nền bếp là một hình vuông, mỗi cạnh tám viên gạch, và lạnh chân mèo lắm. Vì thế Oliver đặt mua một tấm thảm, nói cho đúng là hai tấm, vì cửa hàng không có tấm lớn: một hình vuông cạnh năm và một hình vuông cạnh ba. Cậu bảo gộp lại thì thành hình vuông cạnh tám, và ghi luôn vào đơn đặt hàng.

$$(5+3)^2=5^2+3^2$$

Thảm được đưa đến và trải ở hai góc. Euclid bước qua cả hai tấm mà không thèm nhìn, rồi nằm xuống nền gạch trống. Chỗ trống thì còn nhiều lắm. *Có bao nhiêu viên gạch chưa được phủ? Và dòng chữ trên đơn đặt hàng của Oliver sai ở chỗ nào?*

![Hình 4. Nền bếp với hai tấm thảm.](figs/04-vi.svg)

Vế trái là $64$, còn vế phải là $25+9=34$. Có ba mươi viên gạch chưa được phủ, gồm hai mảnh năm nhân ba. Nhân bình phương của một tổng ra thì được bốn số hạng:

$$(a+b)(a+b)=aa+ab+ba+bb=a^2+2ab+b^2.$$

Dòng chữ của Oliver chỉ đúng khi $a$ hoặc $b$ bằng $0$, tức là khi một trong hai tấm thảm không hề có.

Từ dấu ngoặc đầu, ta lấy $a$ hoặc $b$. Từ dấu ngoặc sau, ta cũng lấy $a$ hoặc $b$, và ta làm theo mọi cách có thể. Đó đúng là việc Euclid vẫn làm. Ở phiến đá đầu, Euclid rẽ trái hoặc rẽ phải, ở phiến đá sau cũng vậy. Nếu viết $a$ thay cho trái và $b$ thay cho phải thì mười sáu đường của con mèo chính là mười sáu tích sinh ra từ bốn dấu ngoặc.

$$(a+b)^4=(a+b)(a+b)(a+b)(a+b)$$

Đường PPTT thành $bbaa$, đường TPTP thành $abab$. Cả hai đều là $a^2b^2$, vì trong một tích thì thứ tự không quan trọng. Có sáu đường rẽ phải hai lần, nên $a^2b^2$ xuất hiện sáu lần:

$$(a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4.$$

Thử với $a=2$ và $b=1$: $16+32+24+8+1=81$, và $3^4=81$. Phép thử chỉ cho biết ta không tính nhầm trong trường hợp này. Lý do thì nằm ở những đường đi, và lý do ấy dùng được cho bao nhiêu dấu ngoặc cũng được. Đó là **định lý nhị thức**: các số ở hàng $n$ của tam giác là hệ số của các số hạng trong $(a+b)^n$. *Nhị thức* là tổng của hai số hạng, như $a+b$, còn *hệ số* là số đứng trước một số hạng. Vậy các con số của mèo Euclid lấy tên từ mấy dấu ngoặc.

::: {.verse}
**Đơn đặt thảm**

| Một tấm năm nhân năm,
| Một tấm ba nhân ba.
| Mèo bước qua, đến nằm
| Chỗ chẳng có thảm hoa.
|
| Đo một cạnh thì vừa,
| Năm với ba là tám.
| Nhân lên thì còn thừa
| Hai khoảng không có thảm.
:::

## Từ hàng này sang hàng kia

Định lý này cũng chứng minh được bằng quy nạp, như các khẳng định ở mục 7.2. Với hàng $0$, cả hai vế đều là $1$. Bây giờ giả sử hàng $1,4,6,4,1$ đã đúng cho bốn dấu ngoặc, và nhân thêm dấu ngoặc thứ năm. $a^3b^2$ từ đâu ra? Từ $a^3b$ nhân với $b$, và từ $a^2b^2$ nhân với $a$. Số hạng thứ nhất có bốn lần, số hạng thứ hai có sáu lần. Vậy $a^3b^2$ xuất hiện $4+6=10$ lần, và đó chính là số nằm dưới $4$ và $6$ trong tam giác.

![Hình 5. Một dấu ngoặc mới đưa mỗi số đến hai chỗ ở hàng sau: nhân với a thì sang trái, nhân với b thì sang phải.](figs/05-vi.svg)

Trong bước này chẳng có gì phụ thuộc vào số bốn. Ở hàng nào thì mỗi số cũng đi đến hai chỗ, và ở mỗi chỗ bên trong có hai số gặp nhau, đúng hai số mà quy tắc bảo cộng. Vậy bước ấy dùng được từ mỗi $n$ sang $n+1$, và cùng với hàng đầu tiên thì ta có định lý cho mọi số tự nhiên $n$. Cả $n=0$ cũng ổn: không có dấu ngoặc nào thì được $1$.

## Không cần những hàng ở trên

Nếu chỉ có quy tắc thì muốn biết $\binom{10}{3}$ phải viết đủ các hàng cho đến hàng số $10$. Alice tìm một lối ngắn hơn. *Có bao nhiêu cách chọn ba lần rẽ trong mười lần, để rẽ phải ở đúng ba lần ấy?*

Cô bé lấy một trường hợp nhỏ trước, hai lần rẽ trong năm lần. Chọn một lần thì có $5$ khả năng, rồi chọn lần nữa thì còn $4$. Vậy là $5\cdot4=20$. Nhưng "chọn lần rẽ số hai rồi lần rẽ số bốn" cho cùng một đường với "chọn lần rẽ số bốn rồi lần rẽ số hai". Cặp nào cũng bị đếm hai lần, mà một nửa của $20$ là $10$. Đó là số $10$ ở hàng số $5$.

Với ba lần trong mười lần thì ta đếm được $10\cdot9\cdot8=720$. Lần này mỗi cách chọn bị đếm mấy lần? Lấy các lần rẽ số $2$, số $4$ và số $9$. Có sáu thứ tự để kể chúng ra: $2,4,9$ rồi $2,9,4$ rồi $4,2,9$ rồi $4,9,2$ rồi $9,2,4$ rồi $9,4,2$. Số kể đầu tiên có ba khả năng, số thứ hai còn hai, số cuối chỉ còn một, và $3\cdot2\cdot1=6$. Vậy có $\frac{720}6=120$ cách. Với $k$ lần rẽ thì có $k!$ thứ tự, và ta chia cho $k!$.

| Cách tìm số đường | Phải làm gì | Hợp với việc nào |
|---|---|---|
| kê ra các đường | viết T và P theo mọi thứ tự | hàng ngắn, và để hiểu chuyện gì đang xảy ra |
| dùng quy tắc | cộng hai số ở trên | cả một hàng, và chứng minh bằng quy nạp |
| chọn các lần rẽ | nhân, rồi chia cho số thứ tự | một số riêng lẻ ở tận dưới sâu |

Ba cách cho cùng một kết quả không phải do tình cờ, vì cả ba đều đếm cùng một thứ. Tên gọi cũng từ đó mà ra. Chọn $k$ lần rẽ trong $n$ lần cũng như chọn $k$ thứ trong $n$ thứ bất kỳ: hai quả táo trong năm quả, hay ba người bạn trong mười người cho một chiếc thuyền ba chỗ.

## Con đường đã đi

![Hình 6. Cái gì dựa vào cái gì. Các lần rẽ của con mèo và các chữ lấy từ dấu ngoặc cho cùng những dãy chữ, và các số của tam giác đếm những dãy ấy.](figs/06-vi.svg)

Suốt mười sáu buổi tối sau đó, trên phiến đá ở giữa có một con cá mòi, còn Euclid lại đi mỗi đường một lần. Sáu lần con mèo xuống trúng ngay chỗ con cá. Mười con kia nó cũng ăn, chỉ muộn chừng bốn giây, vì mèo biết đi ngang. Nhưng từ đó tối nào Euclid cũng nằm trên đầu gối Oliver.

Chỉ còn ông giữ đèn là có chuyện lo. Người dưới thung lũng không chịu tin Alice, cũng không chịu tin giáo sư, rằng ngọn đèn nào rồi cũng sẽ cháy. Họ đòi một tờ giấy có đóng dấu, lấy ở ô cửa nhỏ có song sắt dưới chân cầu thang. Ngồi sau ô cửa là một người thư ký chỉ biết nói hai câu, *được* và *không được*. Người ấy chưa từng thấy một ngọn đèn nào. Phải đẩy cái gì qua ô cửa để người ấy nói *được* cho tất cả các bậc cùng một lúc?

## Bí mật toán học

> **Hệ số nhị thức.** Với các số tự nhiên $n$ và $k$,
> $$\binom n0=1,\qquad \binom0{k+1}=0,\qquad \binom{n+1}{k+1}=\binom nk+\binom n{k+1}.$$
>
> **Số cách chọn.** $\binom nk$ là số cách chọn $k$ thứ trong $n$ thứ. Nếu $0\le k\le n$ thì
> $$\binom nk=\frac{n!}{k!\,(n-k)!}\qquad\text{và}\qquad \binom nk=\binom n{n-k}.$$
>
> **Định lý nhị thức.** Với mọi số thực $a$, $b$ và mọi số tự nhiên $n$,
> $$(a+b)^n=\sum_{k=0}^{n}\binom nk a^{n-k}b^k.$$
>
> **Tổng của một hàng.** $\sum_{k=0}^{n}\binom nk=2^n$, và với $n\ge1$ còn có $\sum_{k=0}^{n}(-1)^k\binom nk=0$.

Khung này dùng ký hiệu để nói lại những việc con mèo đã làm. $\binom nk$ không phải là phân số. Nó nói: hàng $n$, phiến $k$. Dòng đầu bắt đầu từ phiến ngoài cùng bên trái, nơi chỉ có một đường dẫn đến. Rồi nó nói hàng $0$ ngoài một phiến ấy thì không còn phiến nào, và sau cùng là quy tắc với hai phiến ở trên. Nếu $k$ lớn hơn $n$ thì giá trị là $0$, vì không thể chọn sáu thứ trong năm thứ.

Trong công thức có giai thừa, lấy $n!$ chia cho $(n-k)!$ thì còn lại đúng $k$ thừa số đầu, như $\frac{5!}{3!}=5\cdot4$, còn $k!$ là số thứ tự. Tổng thứ nhất là định lý với $a=b=1$. Tổng sau là định lý với $a=1$ và $b=-1$. Ở đó $(-1)^k$ bằng $1$ khi $k$ chẵn và bằng $-1$ khi $k$ lẻ, nên dòng ấy nói rằng số đường chẵn bằng số đường lẻ. Phải có $n\ge1$, vì chỉ khi ấy mới có $0^n=0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hỏi về lần rẽ cuối cùng | Hai phiến đá ở trên mỗi phiến đá | Quy tắc làm ra từng hàng |
| Mỗi đường đi là một cách chọn | Rẽ phải ở những lần nào? | $\binom nk$, số cách chọn $k$ trong $n$ |
| Mỗi số hạng nhân với từng số hạng của ngoặc kia | Nền gạch trống giữa hai tấm thảm | $(a+b)^2=a^2+2ab+b^2$ |
| Từ mỗi dấu ngoặc lấy một chữ | PPTT thành $bbaa$ | Định lý nhị thức |
| Mỗi số đi đến hai chỗ | Thêm một dấu ngoặc | Bước quy nạp |
| Chia cho số thứ tự | Chọn lần 2 rồi lần 4 cũng như lần 4 rồi lần 2 | Tìm một số mà không cần các hàng ở trên |

## Thử nghĩ xem

1. Hãy viết hàng số $7$ và hàng số $8$. Thử lại cả hai bằng tổng của hàng.
2. Dùng tam giác để tính $(x+2)^3$. Thử lại kết quả với $x=1$.
3. Sáu người bạn, ba chỗ ngồi: có bao nhiêu cách chọn? Và nếu số chỗ là bao nhiêu cũng được, từ $0$ đến $6$, thì có bao nhiêu cách?

::: {.answers}
**Lời giải.** 1. Hàng số $6$ là $1,6,15,20,15,6,1$. Vậy hàng số $7$ là $1,7,21,35,35,21,7,1$ với tổng $128=2^7$, và hàng số $8$ là $1,8,28,56,70,56,28,8,1$ với tổng $256=2^8$. 2. Hàng số $3$ cho $x^3+3x^2\cdot2+3x\cdot2^2+2^3=x^3+6x^2+12x+8$. Với $x=1$ ta được $1+6+12+8=27=3^3$. 3. $\binom63=\frac{6\cdot5\cdot4}6=20$. Nếu số chỗ là bao nhiêu cũng được thì mỗi người hoặc đi hoặc ở lại, nên có $2^6=64$ cách, đúng bằng tổng của hàng số $6$.
:::

## Ghi chú lịch sử

**Sáu hàng vào năm 1261.** Nhà toán học Trung Hoa Dương Huy (Yang Hui) viết một cuốn sách vào năm 1261 để giải thích một bộ sách tính toán cổ. Trong đó có hình tam giác này, viết đến hàng thứ sáu. Dương Huy nói rõ mình lấy ở đâu: từ một cuốn sách của Giả Hiến (Jia Xian), người sống trước ông. Ngày nay người ta thường gọi tam giác theo tên ông Blaise Pascal người Pháp, sinh sau đó gần bốn trăm năm. Cứ hỏi về lần rẽ cuối cùng của con mèo là ai biết cộng cũng tìm lại được chúng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Yang Hui", MacTutor History of Mathematics Archive.*

**Vô số trường hợp, một chứng minh ngắn.** Trong luận văn về tam giác số học, Pascal có một mệnh đề về hai ô đứng cạnh nhau trong một hàng. Ông viết rằng mệnh đề ấy có vô số trường hợp, vậy mà ông sẽ đưa ra một chứng minh rất ngắn, nhờ hai bổ đề. Bổ đề đầu: mệnh đề đúng ở hàng có hai ô. Bổ đề sau: nếu mệnh đề đúng ở một hàng nào đó thì nhất thiết đúng ở hàng liền sau. Từ đó, ông viết tiếp, ta thấy mệnh đề nhất thiết đúng ở mọi hàng. Đó là ngọn đèn đầu và cánh tay đồng, viết cho một tam giác.

*Nguồn: Blaise Pascal, "Traité du triangle arithmétique", Conséquence douzième, Wikisource tiếng Pháp.*
