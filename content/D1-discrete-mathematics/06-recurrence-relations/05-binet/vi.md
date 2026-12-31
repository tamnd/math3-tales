---
title: Số nguyên từ một con số lẻ
form: 2
quote: "Thưa ngài, chiều dài này sau dấu phẩy còn dài lắm. Tôi xin tính tiền theo từng chữ số."
by: "Bà thợ cắt đá, trong thư gửi Tòa Thị chính"
---

Bà thợ cắt đá đã nhận đủ loại đơn đặt hàng, nhưng chưa thấy đơn nào có dấu căn. Bà đọc đi đọc lại hai lượt. Rồi bà lấy chiếc cưa dài nhất cùng một cái hộp rỗng để đựng vụn đá, và sang Chi nhánh lát đường xem ai là người viết.

Người viết là Oliver. Lá thư cũ của Tòa Thị chính đang nằm trên bàn, hỏi số lối đi dài một trăm mét lát bằng viên ngắn và viên dài thường. Quy tắc là $p_n=p_{n-1}+p_{n-2}$, chẳng cộng thêm gì, nên có thể đoán một lũy thừa rồi đem chia, như với những viên đá sơn màu:

$$x^2=x+1.$$

Oliver đã thử hết những số nguyên mà cậu thích. Với số 1 thì vế trái là 1, vế phải là 2. Với số 2 thì vế trái là 4, vế phải là 3. Vậy nghiệm phải nằm ở giữa, và đến đấy thì cậu bí. Cậu bèn viết thư mời người có nghề.

## Hai nghiệm

Nghiệm ấy tìm được chính xác. Bớt $x$ ở cả hai vế rồi cộng thêm $\frac14$. Khi ấy vế trái là một bình phương, $(x-\frac12)^2$, còn vế phải là $\frac54$. Vậy $x-\frac12$ bằng một nửa căn bậc hai của 5, hoặc bằng số đối của số ấy. Nghiệm lớn gọi là $\varphi$, nghiệm kia gọi là $\psi$. Đó là hai chữ cái Hy Lạp, đọc là phi và psi.

$$\begin{gathered}\varphi=\frac{1+\sqrt5}2=1{,}61803\ldots\\\psi=\frac{1-\sqrt5}2=-0{,}61803\ldots\end{gathered}$$

![Hình 1. Đường cong $x^2$ và đường thẳng $x+1$. Hai đường gặp nhau ở hai chỗ, và chẳng chỗ nào là số nguyên.](figs/01-vi.svg)

Cả hai đều là những con số lẻ. Lẻ ở đây không phải như 1, 3, 5. Oliver gọi như thế những số mà sau dấu phẩy các chữ số cứ chạy mãi, chẳng bao giờ quay vòng lặp lại. Lũy thừa của chúng trông cũng chẳng khá hơn: $1{,}618$, $2{,}618$, $4{,}236$, $6{,}854$, $11{,}090$, số nào cũng mới chỉ viết đến ba chữ số. Vậy mà phải lấy những dãy như thế trộn thành số lối đi 1, 2, 3, 5, 8. Oliver không tin nổi. Cậu bảo, trộn hai cái đuôi dài vô tận thì chỉ được cái đuôi thứ ba. Xưa nay chưa ai lát nửa lối đi, càng không ai lát lối đi có dấu căn.

Bà thợ cắt đá đặt chiếc hộp xuống đất. Theo bà thì thế nào cũng có vụn.

## Chẳng có gì rơi vào hộp

Bà cắt một viên dài $\varphi$ mét, cố gắng đúng được đến đâu hay đến đó. Sắp cắt đến viên dài $\varphi^2$ mét, tay đã cầm cưa, thì Alice ngăn lại. Viên ấy chẳng cần phải cắt. Vì câu hỏi nào đã dẫn đến $\varphi$? Người ta đi tìm một số mà bình phương bằng chính số ấy cộng thêm 1:

$$\varphi^2=\varphi+1.$$

Vậy chỉ cần lấy một viên dài $\varphi$ mét và một viên ngắn dài một mét đặt nối nhau là có $\varphi^2$ mét, đúng tuyệt đối, chẳng rơi hạt vụn nào. Lũy thừa tiếp theo thì sao? Nhân với $\varphi$ một lần nữa, và hễ gặp bình phương thì lại đổi:

$$\varphi^3=\varphi^2+\varphi=(\varphi+1)+\varphi=2\varphi+1.$$

Đó là hai viên dài $\varphi$ mét và một viên dài một mét. Cứ thế mà làm tiếp.

![Hình 2. Các lũy thừa của phi, xếp bằng những viên đá nguyên thuộc hai loại: loại dài phi mét và loại dài một mét.](figs/02-vi.svg)

| Lũy thừa | Số viên dài $\varphi$ mét | Số viên dài một mét |
|---|---:|---:|
| $\varphi^1$ | 1 | 0 |
| $\varphi^2$ | 1 | 1 |
| $\varphi^3$ | 2 | 1 |
| $\varphi^4$ | 3 | 2 |
| $\varphi^5$ | 5 | 3 |
| $\varphi^6$ | 8 | 5 |

Oliver dò ngón tay dọc theo các cột. Các lối đi nằm cả ở đó. Hóa ra chẳng có gì lẻ thêm ra. Mọi cái lẻ nằm trọn trong một viên $\varphi$, và ta chỉ đếm xem cần viên ấy mấy lần.

Về sau cũng phải như thế. Giả sử một lũy thừa cần 8 viên dài $\varphi$ mét và 5 viên dài một mét. Nhân với $\varphi$ thì tám viên trước thành tám cái $\varphi^2$, tức là 8 viên $\varphi$ và 8 viên một mét. Năm viên sau thành 5 viên $\varphi$. Cộng lại là $8+5=13$ và 8. Vậy số mới ở cột đầu là tổng của hai số trên dòng cũ, còn cột sau luôn đi chậm hơn cột đầu một dòng.

Cột đầu, 1, 1, 2, 3, 5, 8, là dãy các **số Fibonacci** $F_n$, với $F_0=0$ và $F_1=1$. Đó là dãy số lối đi, thêm một số 1 đứng trước, nên $p_n=F_{n+1}$. Với mọi $n$ từ 1 trở lên, bảng trên nói rằng

$$\varphi^n=F_n\,\varphi+F_{n-1}.$$

::: {.verse}
**Chiếc hộp đựng vụn**

| Bà mang cưa đến bên hè,
| Mang thêm chiếc hộp, đợi nghe vụn rời.
| Nối hai loại đá hẳn hoi,
| Viên nào cũng trọn, chẳng rơi hạt nào.
| Hộp không lại xách qua rào,
| Khóa hai lần khóa, đem vào cất đi.
:::

## Nghiệm kia giúp một tay

Tuy vậy, dòng nào cũng còn một chữ $\varphi$, mà chẳng ai lát được $F_n\varphi$ lối đi. Đến đây thì cần nghiệm kia. Bà thợ không cắt được viên dài $\psi$ mét, vì số ấy nhỏ hơn 0. Nhưng tính toán thì vẫn được. Cả bảng trên chỉ dùng đúng một điều, là bình phương của số ấy bằng số ấy cộng 1. Với $\psi$ điều này cũng đúng, nên $\psi$ cũng có đúng bảng ấy, với đúng những số nguyên ấy. Lấy hai dòng của lũy thừa bậc năm:

$$\begin{aligned}\varphi^5&=5\varphi+3\\\psi^5&=5\psi+3\end{aligned}$$

Lấy dòng trên trừ dòng dưới. Số 3 mất đi, còn lại $5(\varphi-\psi)$. Mà hiệu của hai nghiệm là $\sqrt5$, vì một nghiệm hơn $\frac12$ đúng nửa $\sqrt5$, nghiệm kia kém $\frac12$ đúng nửa $\sqrt5$. Vậy hiệu của hai lũy thừa bậc năm bằng đúng $5$ lần $\sqrt5$. Ở chỗ thứ $n$ thì bằng $F_n$ lần $\sqrt5$, vì thế

$$F_n=\frac{\varphi^n-\psi^n}{\sqrt5}.$$

![Hình 3. Hai dòng của lũy thừa bậc năm. Phần giống nhau mất đi, còn lại một số nguyên lần căn bậc hai của 5.](figs/03-vi.svg)

Công thức đầy dấu căn mà lại cho số nguyên là vì thế. Chẳng có phép màu nào, cũng chẳng có làm tròn. Hiệu của hai lũy thừa chứa căn của 5 một số nguyên lần, rồi ta đem chia cho căn của 5. Nói theo kiểu những viên đá sơn màu thì hai số phần là $\frac1{\sqrt5}$ và $-\frac1{\sqrt5}$.

## Số mười bảy

Số $\psi$ nằm giữa $-1$ và 0, nên các lũy thừa của $\psi$ mỗi lúc một gần 0, và đem chia cho $\sqrt5$ thì chúng luôn cách số 0 chưa đến một nửa. Bỏ chúng đi thì ta chỉ lệch khỏi số đúng chưa đến một nửa, và số nguyên gần nhất chính là số đúng.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $\varphi^n:\sqrt5$ | $0{,}724$ | $1{,}171$ | $1{,}894$ | $3{,}065$ | $4{,}960$ | $8{,}025$ |
| $F_n$ | 1 | 1 | 2 | 3 | 5 | 8 |

![Hình 4. Thương cách số Fibonacci bao xa. Thương lần lượt nằm dưới rồi nằm trên, và không bao giờ ra khỏi dải nửa đơn vị.](figs/04-vi.svg)

Oliver hết giận ngay và muốn tính luôn cho một trăm mét, lấy $1{,}618$ thay cho $\varphi$. Suốt một hồi lâu mọi chuyện đều ổn. Nhưng với $n=17$ cậu được $1596{,}43$, tức là 1596, trong khi quy tắc nói 1597. Cậu đã cắt đuôi sau ba chữ số, và mỗi lần nhân thì sai số nhỏ ấy lại lớn thêm. Với một trăm mét thì phải biết hơn hai mươi chữ số của $\varphi$. Công thức giải thích các con số và cho biết chúng lớn nhanh đến đâu. Còn muốn đếm chính xác tuyệt đối thì bà thợ cắt đá có cách hay hơn.

Bà bảo tấm nào dài thì bà cắt ở giữa. Vậy hãy nhìn vào giữa một lối đi mười mét. Hoặc ở đó có mạch, và trước mạch là 5 mét tùy ý, sau mạch là 5 mét tùy ý, được $8\cdot8$ lối. Hoặc có một viên dài nằm vắt qua chỗ giữa, trước viên ấy là 4 mét, sau là 4 mét, được $5\cdot5$ lối. Cộng lại là $64+25=89$, đúng con số của lá thư đầu tiên. Với hai chiều dài $m$ và $n$ bất kỳ từ hai mét trở lên,

$$p_{m+n}=p_m\,p_n+p_{m-1}\,p_{n-1}.$$

![Hình 5. Một lối đi mười mét, cắt ở giữa. Hoặc có mạch, hoặc có một viên dài nằm vắt qua.](figs/05-vi.svg)

Quy tắc cho họ $p_{10}$ đến $p_{13}$, là 89, 144, 233 và 377. Từ đó họ nhảy.

| Mét | Cắt thế nào | Số lối |
|---:|---|---:|
| 23 | $144\cdot233+89\cdot144$ | 46 368 |
| 24 | $233\cdot233+144\cdot144$ | 75 025 |
| 25 | $233\cdot377+144\cdot233$ | 121 393 |
| 49 | 24 và 25 | 12 586 269 025 |
| 50 | 25 và 25 | 20 365 011 074 |
| 100 | 50 và 50 | 573 147 844 013 817 084 101 |

Có hai mươi mốt chữ số, và chữ số nào cũng đúng. Alice viết vào ô của Tòa Thị chính, cái ô vẫn bé tí như cũ. Chín chữ số cuối phải viết sang mặt sau.

## Con đường đã đi

![Hình 6. Từ đơn đặt hàng có dấu căn đến một số nguyên.](figs/06-vi.svg)

::: {.verse}
**Hai con số lẻ**

| Hai con số lẻ chung lời:
| Bình phương tôi, đổi ra tôi, một kèm.
| Hai dòng viết cạnh mà xem,
| Phần nguyên giống hệt, ta đem trừ liền.
| Còn căn năm, mấy lần nguyên,
| Chia căn, số lối hiện lên rõ ràng.
:::

Bà thợ cắt đá xách chiếc hộp rỗng về nhà. Oliver thì để ý thấy, ở mấy dòng cuối họ gần như chỉ đem một số nhân với chính số ấy. Làm thế nhanh thật. Nếu có một quy tắc chỉ làm mỗi việc đó, số mới nào cũng là số cũ nhân với chính mình, thì sẽ ra sao?

## Bí mật toán học

> Phương trình $x^2=x+1$ có hai nghiệm là $\varphi=\frac{1+\sqrt5}2$, gọi là **tỉ số vàng**, và $\psi=\frac{1-\sqrt5}2$. Với các **số Fibonacci** $F_0=0$, $F_1=1$, $F_n=F_{n-1}+F_{n-2}$ và với mọi $n\ge1$,
>
> $$\begin{gathered}\varphi^n=F_n\,\varphi+F_{n-1},\qquad\psi^n=F_n\,\psi+F_{n-1}\\F_n=\frac{\varphi^n-\psi^n}{\sqrt5}\end{gathered}$$
>
> Dòng cuối là **công thức Binet**. $F_n$ là số nguyên gần $\varphi^n:\sqrt5$ nhất. Số lối đi dài $n$ mét là $p_n=F_{n+1}$.

Ba dấu chấm sau $1{,}61803$ cho biết các chữ số còn kéo dài mãi. Ở dòng công thức đầu, $F_n$ và $F_{n-1}$ là số nguyên. Mọi phần không nguyên đều nằm trong $\varphi$ và $\psi$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đổi bình phương | $\varphi^2$ là một viên $\varphi$ và một viên 1 mét | Giữ cho lũy thừa cao vẫn gọn |
| Hai nghiệm chung một quy tắc | Hai dòng cùng có số 5 và số 3 | Trừ đi thì phần nguyên mất |
| Công thức Binet | Chiếc hộp đựng vụn vẫn rỗng | Thấy dãy lớn lên thế nào |
| Nghiệm nhỏ | $1596{,}43$ và số 1597 | Số nguyên gần nhất là đúng, nếu $\varphi$ đủ chính xác |
| Cắt ở giữa | Có mạch, hoặc có viên vắt qua | Nhảy xa mà chỉ dùng số nguyên |

## Thử nghĩ xem

1. Dãy 1, 3, 4, 7, 11, 18 có cùng quy tắc nhưng khác số đầu. Dãy ấy cần bao nhiêu phần $\varphi^n$ và bao nhiêu phần $\psi^n$? Gợi ý: hãy tính $\varphi+\psi$ và $\varphi^2+\psi^2$.
2. Chia mỗi số lối đi cho số đứng trước: $\frac32,\frac53,\frac85,\frac{13}8$. Các thương ấy tiến lại gần số nào, và vì sao chúng lần lượt nằm dưới rồi nằm trên số ấy?
3. Vì sao công thức $p_{m+n}=p_mp_n+p_{m-1}p_{n-1}$ không đếm lối nào hai lần, và vì sao không bỏ sót lối nào?

::: {.answers}
**Lời giải.** 1. Trong $\varphi+\psi$, hai dấu căn triệt tiêu nhau, và tổng bằng 1. Vì $\varphi^2=\varphi+1$ và $\psi^2=\psi+1$, tổng hai bình phương là $1+2=3$. Vậy cả hai số phần đều bằng 1, và dãy là $\varphi^n+\psi^n$. Đó là các số Lucas. 2. Chúng tiến lại gần $\varphi$. Khi $n$ lớn thì lũy thừa của $\psi$ hầu như không đáng kể, số lối gần bằng $\varphi^{n+1}:\sqrt5$, nên đi từ chỗ này sang chỗ kế tiếp là gần như nhân với $\varphi$. Vì $\psi$ âm nên lũy thừa của $\psi$ lúc cộng vào, lúc trừ đi. Vậy các thương là $1{,}5$, rồi $1{,}667$, rồi $1{,}6$, rồi $1{,}625$. 3. Sau $m$ mét thì hoặc có mạch, hoặc không có, chẳng bao giờ được cả hai, nên không lối nào thuộc cả hai nhóm. Nếu không có mạch thì viên đá nằm ở chỗ ấy phải là viên dài, mỗi bên một mét. Vậy trước viên ấy còn $m-1$ mét, sau viên ấy còn $n-1$ mét, và lối nào cũng thuộc một trong hai nhóm.
:::

## Ghi chú lịch sử

**Công thức của ai?** Công thức mang tên Jacques Binet, người viết ra năm 1843. Nhưng ông không phải người đầu tiên. Abraham de Moivre đã tìm ra từ lâu trước đó, vào năm 1718. Vậy là công thức phải đợi 125 năm mới có tên. Cũng trong năm 1843, Binet được bầu vào Viện Hàn lâm Khoa học Paris, và đến năm 1856 thì ông làm chủ tịch viện.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jacques Philippe Marie Binet", MacTutor History of Mathematics.*

**Đếm hoa hướng dương.** Trên mặt bông hướng dương, các hạt xếp thành những vòng xoắn, có vòng xoắn sang trái, có vòng xoắn sang phải. Người ta hay nói số vòng xoắn lúc nào cũng là số Fibonacci. Năm 2016 có một bài báo kể về một cuộc thí nghiệm với những người tình nguyện, họ đã góp lại 657 bông hướng dương. Trong 768 lần đếm đủ rõ ràng, có 565 lần ra số Fibonacci, tức là khoảng ba phần tư. Có 49 lần nữa thiếu đúng một vòng, và 17 lần thừa đúng một vòng.

*Nguồn: J. Swinton, E. Ochu và nhiều người khác, "Novel Fibonacci and non-Fibonacci structure in the sunflower", Royal Society Open Science 3 (2016).*
