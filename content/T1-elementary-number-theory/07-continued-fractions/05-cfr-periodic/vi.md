---
title: Hoa văn trong những căn bậc hai
form: 2
quote: "Từ hôm đám cưới tới giờ tôi vẫn mở. Không, cảm ơn, tôi không lạnh."
by: "Cái nắp rương"
---

Chiếc rương là của bà ngoại bác Urradom để lại, và sáu mươi năm nay chưa ai đậy nắp được. Trong rương toàn khăn len. Bà đo được con số nào thì đan cho con số ấy một chiếc khăn. Mỗi tầng tháp là một sọc, tầng ghi số mấy thì sọc rộng bấy nhiêu hàng, một sọc xanh lại một sọc cam. Ngặt nỗi tháp của $\sqrt2$ không có tầng cuối, nên chiếc khăn cũng không có sọc cuối.

Oliver vẫn muốn xem tận mắt đầu kia của một chiếc khăn như vậy. Cậu chọn chiếc đính nhãn $\sqrt{14}$ rồi kéo. Bàn đầy khăn, cậu thả tiếp qua cửa sổ. Khăn đi hết sân, qua nhà kho, vắt qua bức tường cuối vườn, và từ bên ngoài vọng vào tiếng cậu đếm: ba, một, hai, một, sáu, một, hai, một, sáu. Một tiếng sau cậu quay về, vì đã tới giờ cơm tối.

"Cứ thế mãi thôi," cậu kể. Alice nhìn ra cửa sổ, chỗ chiếc khăn vắt trên tường. "Cậu mới đi tới bức tường," cô bé nói. "Làm sao cậu biết phía sau tường thế nào?"

## Bảy cái nhãn

Hỏi thế là đúng, vì một danh sách không có cuối thì chẳng ai xem hết được. Nhưng trước hết hai bạn lấy thêm vài chiếc khăn, thấy gì chép nấy.

![Hình 1. Chiếc khăn của căn bậc hai của 14. Sọc đầu là nóc tháp, sau đó hoa văn 1, 2, 1, 6 trở lại hết lần này đến lần khác.](figs/01-vi.svg)

| Nhãn | Nóc | Các tầng bên dưới |
|---|---:|---|
| $\sqrt2$ | $1$ | $2,2,2,2,2,2,\dots$ |
| $\sqrt3$ | $1$ | $1,2,1,2,1,2,\dots$ |
| $\sqrt5$ | $2$ | $4,4,4,4,4,4,\dots$ |
| $\sqrt6$ | $2$ | $2,4,2,4,2,4,\dots$ |
| $\sqrt7$ | $2$ | $1,1,1,4,1,1,1,4,\dots$ |
| $\sqrt8$ | $2$ | $1,4,1,4,1,4,\dots$ |
| $\sqrt{14}$ | $3$ | $1,2,1,6,1,2,1,6,\dots$ |

(Không có nhãn $4$ và nhãn $9$, vì căn bậc hai của hai số ấy là số nguyên $2$ và $3$.)

Cả bảy chiếc đều lặp lại. Đó có phải là quy luật không? Alice bấm $\sqrt{14}$ trên chiếc máy tính mười chữ số rồi đi xuống từng tầng. Mười ba tầng dưới nóc đều ổn. Tới tầng sau, đáng lẽ là $2$ thì máy hiện ra $6$. Máy tính đã sai. Ở mỗi tầng ta chia cho một phần dư nhỏ, nên cái sai bé tí ở chữ số thứ mười cứ lớn dần, cho tới lúc lớn hơn cả con số của tầng. Phải tính mà không đụng đến chữ số nào.

## Con số quay trở lại

Ta đo $\sqrt{14}$ và cứ để nguyên dấu căn. Căn này nằm giữa $3$ và $4$, nên phần nguyên là $3$, phần dư là $\sqrt{14}-3$. Bây giờ phải lấy $1$ chia cho phần dư. Một hình vẽ sẽ giúp ta. Lấy một hình vuông diện tích $14$, cắt bỏ một hình vuông $3$ nhân $3$ ở góc. Còn lại một miếng hình thước thợ, tức là hình chữ L, diện tích $5$. Cắt miếng ấy một nhát rồi ghép lại, ta được một băng rộng $\sqrt{14}-3$ và dài $\sqrt{14}+3$.

![Hình 2. Phần còn lại của hình vuông xếp thành một băng. Rộng nhân dài bằng 14 trừ 9.](figs/02-vi.svg)

Vậy là $(\sqrt{14}-3)(\sqrt{14}+3)=5$, và từ đó

$$\frac1{\sqrt{14}-3}=\frac{\sqrt{14}+3}5\approx1{,}348.$$

Đây là con số bước vào tầng $1$. Ta gọi đó là vị khách của tầng ấy. Phần nguyên của khách là $1$, phần dư lại đem lấy $1$ chia cho, và cứ thế:

| Tầng | Vị khách | Khoảng | Phần nguyên | Phần dư |
|---:|---|---:|---:|---|
| $0$ | $\sqrt{14}$ | $3{,}742$ | $3$ | $\sqrt{14}-3$ |
| $1$ | $\frac{\sqrt{14}+3}5$ | $1{,}348$ | $1$ | $\frac{\sqrt{14}-2}5$ |
| $2$ | $\frac{\sqrt{14}+2}2$ | $2{,}871$ | $2$ | $\frac{\sqrt{14}-2}2$ |
| $3$ | $\frac{\sqrt{14}+2}5$ | $1{,}148$ | $1$ | $\frac{\sqrt{14}-3}5$ |
| $4$ | $\sqrt{14}+3$ | $6{,}742$ | $6$ | $\sqrt{14}-3$ |

Hãy nhìn phần dư cuối cùng: $\sqrt{14}-3$, đúng bằng phần dư ở nóc. Vì thế khách của tầng $5$ là khách của tầng $1$, và mọi chuyện từ tầng $1$ sẽ phải xảy ra lần nữa, rồi lần nữa. Phía sau bức tường, chiếc khăn chẳng còn cách nào khác. Người ta kẻ một vạch trên đoạn lặp lại và viết:

$$\sqrt{14}=[3;\overline{1,2,1,6}].$$

Ở tầng một triệu có số $6$, chẳng ai phải leo xuống tận đó để xem. Các giản phân của $\sqrt{14}$ vì thế cũng biết được hết, muốn bao nhiêu có bấy nhiêu, không cần đến máy tính.

## Bốn chiếc ghế

Đó mới là một chiếc khăn. Biết đâu với con số khác, phần dư lúc nào cũng mới, mới mãi? Hãy nhìn lại các vị khách. Tất cả đều có dạng $\frac{\sqrt{14}+P}Q$ với hai số nguyên $P$ và $Q$. Ta hình dung mỗi cặp số như thế có một chiếc ghế, và khách ngồi vào chiếc ghế ghi hai số của mình.

Ta đi theo vị khách của tầng $1$. Đó là $\frac{\sqrt{14}+3}5$, ngồi ở ghế $P=3$, $Q=5$. Phần nguyên là $1$, tức là $\frac55$. Bớt đi:

$$\frac{\sqrt{14}+3}5-\frac55=\frac{\sqrt{14}-2}5.$$

Đây là phần dư. Bây giờ lấy $1$ chia cho phần dư ấy, rồi nhân cả tử lẫn mẫu với $\sqrt{14}+2$. Băng giấy ở Hình 2 cho biết $(\sqrt{14}-2)(\sqrt{14}+2)$ bằng $14-4$:

$$\frac5{\sqrt{14}-2}=\frac{5(\sqrt{14}+2)}{14-4}=\frac{\sqrt{14}+2}2.$$

Vị khách tiếp theo ngồi ở ghế $P=2$, $Q=2$. Hai số ấy từ đâu ra? Số $P$ mới là $1\cdot5-3$, tức phần nguyên nhân $Q$ rồi trừ $P$ cũ. Số $Q$ mới là $\frac{14-2^2}5$. Với phần nguyên $a$, tầng nào cũng tính như thế:

$$P\text{ mới}=a\cdot Q-P,\qquad Q\text{ mới}=\frac{14-(P\text{ mới})^2}Q.$$

Thử lại từ chiếc ghế thứ hai. Phần nguyên của $2{,}871$ là $2$, nên $P$ mới là $2\cdot2-2=2$ và $Q$ mới là $\frac{14-4}2=5$. Đúng là vị khách của tầng $3$ trong bảng.

Thế là ghế này biết ghế kế tiếp. Chỉ cần hai số $P$, $Q$ là đủ, và một chiếc ghế vừa có người ngồi lần thứ hai thì mọi thứ lặp lại.

Giờ ta đếm ghế. Có hai điều giúp ta, cả hai đều được chứng minh trong phần Bí mật toán học. Ở dưới nóc, $P$ là số nguyên dương nhỏ hơn $\sqrt{14}$. Còn $Q$ là ước của $14-P^2$ và nằm giữa $\sqrt{14}-P$ và $\sqrt{14}+P$. Như thế $P$ chỉ có thể là $1$, $2$ hoặc $3$:

- $P=1$: $Q$ là ước của $13$ và nằm giữa $2{,}7$ và $4{,}7$. Không có số nào.
- $P=2$: $Q$ là ước của $10$ và nằm giữa $1{,}7$ và $5{,}7$. Đó là $2$ hoặc $5$.
- $P=3$: $Q$ là ước của $5$ và nằm giữa $0{,}7$ và $6{,}7$. Đó là $1$ hoặc $5$.

![Hình 3. Các chấm là những số Q là ước của 14 trừ P bình phương. Chỉ bốn chấm nằm trong giới hạn.](figs/03-vi.svg)

Khách thì vô tận, ghế thì có bốn chiếc.

![Hình 4. Bàn trà của số 14. Trên ghế ghi P và Q, trên mũi tên ghi tầng được đan.](figs/04-vi.svg)

Với một số nguyên dương $d$ khác không phải số chính phương, ta thay $\sqrt{14}$ bằng $\sqrt d$ và mọi việc diễn ra y như vậy. Ghế khi ấy nhiều hơn, có thể còn vài ghế trống, nhưng không bao giờ có vô số ghế. Khăn của những căn bậc hai như thế đều phải lặp lại.

::: {.verse}
**Bốn chiếc ghế**

| Bàn trà kê bốn ghế,
| Khách vào nối đuôi nhau.
| Lưng ghế nào cũng viết
| Tên ghế người vào sau.
|
| Bốn vị kia yên chỗ,
| Bàn kín hết còn đâu.
| Vị thứ năm lẳng lặng
| Lại ngồi vào ghế đầu.
:::

## Chiếc khăn mất nhãn

Dưới đáy rương có một chiếc khăn bị mối nhấm mất nhãn. Các sọc là $2,1,2,1,2,1$ và cứ thế. Khăn này của con số nào? Alice gọi số ấy là $y$. Cắt đi hai sọc đầu, chiếc khăn trông vẫn y như cũ. Vậy bên dưới hai tầng đầu lại là nguyên cả ngọn tháp:

$$y=2+\frac1{1+\frac1y}.$$

![Hình 5. Bên dưới hai tầng đầu của ngọn tháp là chính ngọn tháp ấy.](figs/05-vi.svg)

Phân số ở dưới bằng $\frac y{y+1}$. Nhân cả hai vế với $y+1$, ta được $y^2+y=2y+2+y$, tức là $y^2-2y=2$. Ta đã gặp chuyện này với hình vuông bằng giấy, trong truyện về ông thợ lát gạch: cắt nửa dải ở hai bên rồi trả lại cái góc. Vậy $(y-1)^2=2+1=3$ và $y=1+\sqrt3$. Alice viết cho khăn một cái nhãn mới.

Cách này dùng được cho mọi hoa văn. Dù cắt bao nhiêu sọc, cuối cùng vẫn còn lại một phương trình có $y^2$ với hệ số nguyên, và vài sọc đứng trước hoa văn cũng không hại gì. Tóm lại, một ngọn tháp lặp lại luôn thuộc về một con số là nghiệm của một phương trình bậc hai như thế và không phải là phân số. Con số ấy gọi là số vô tỉ bậc hai, và có dạng $\frac{P+\sqrt d}Q$.

Chiều ngược lại cũng đúng cho mọi số loại này: tháp của chúng sớm muộn gì cũng lặp lại. Chứng minh vẫn là chuyện những chiếc ghế, chỉ khác là lúc đầu có thể có vài vị khách ngồi ngoài giới hạn. Chuyện ấy chẳng mấy chốc sẽ hết; điều này ta tạm tin.

## Đọc xuôi, đọc ngược

Hoa văn của những căn bậc hai có gì chung?

| Căn | Nóc | Hoa văn | Độ dài |
|---|---:|---|---:|
| $\sqrt{13}$ | $3$ | $1,1,1,1,6$ | $5$ |
| $\sqrt{14}$ | $3$ | $1,2,1,6$ | $4$ |
| $\sqrt{19}$ | $4$ | $2,1,3,1,2,8$ | $6$ |
| $\sqrt{61}$ | $7$ | $1,4,3,1,2,2,1,3,4,1,14$ | $11$ |
| $\sqrt{62}$ | $7$ | $1,6,1,14$ | $4$ |
| $\sqrt{63}$ | $7$ | $1,14$ | $2$ |

Hoa văn bắt đầu ngay dưới nóc. Số cuối gấp đôi số ở nóc. Phần đứng trước số cuối thì đọc xuôi hay đọc ngược đều như nhau. Riêng độ dài thì không theo quy tắc nào đơn giản: $61$ cần mười một sọc, $63$ chỉ cần hai.

![Hình 6. Hoa văn của căn bậc hai của 61 xâu thành một vòng hạt. Đọc theo chiều kim đồng hồ, bắt đầu từ chỗ đánh dấu. Nửa trái là ảnh trong gương của nửa phải.](figs/06-vi.svg)

Con số cuối thì dễ hiểu. Vị khách cuối trong bảng của $14$ là $\sqrt{14}+3$, tức căn bậc hai cộng số ở nóc. Phần nguyên của khách là $3+3$, gấp đôi nóc. Bớt phần nguyên đi thì còn đúng phần dư ở nóc, nên hoa văn khép lại ở đây.

Tấm gương thì khó thấy hơn. Phải lật khăn lên xem mặt trái, ở đó vẫn những tầng ấy nhưng đứng theo thứ tự từ dưới lên trên. Chứng minh nằm trong phần Bí mật toán học.

## Chiếc khăn đan dở

Có một chiếc que đan còn cắm trong cuộn len, trên nhãn ghi $\sqrt[3]2$, con số mà lập phương lên thì được $2$. Các sọc là $1,3,1,5,1,1,4,1,1,8,1,14,1,10,2,1,4,12$, và chẳng thấy hoa văn nào.

![Hình 7. Ba mươi sáu tầng đầu của căn bậc ba của 2. Tầng cuối là 534, không vừa khung hình.](figs/07-vi.svg)

Chiếc khăn này không thể lặp lại. Tháp lặp lại thì phải thuộc về một phương trình bậc hai, mà căn bậc ba của $2$ không là nghiệm của phương trình bậc hai nào có hệ số nguyên (điều này ta cũng tạm tin). Có trật tự nào khác không? Các tầng có mãi ở dưới một mức nào đó không, hay sẽ có những tầng lớn mãi lên? Chưa ai biết. Bà cụ dừng tay ở tầng $35$, tầng mang số $534$, rồi đi pha trà.

## Con đường đã đi

![Hình 8. Từ chiếc khăn thả qua cửa sổ đến tấm gương trong hoa văn.](figs/08-vi.svg)

Khách chỉ có một số ghế hữu hạn thì các tầng phải lặp lại, và ta biết trọn cả ngọn tháp không đáy. Những con số là nghiệm của một phương trình bậc hai thì được như vậy, và ngoài chúng ra không còn ngọn tháp nào lặp lại.

::: {.verse}
**Chiếc khăn số mười bốn**

| Một, hai, một, sáu, bà đan,
| Khăn qua cửa sổ, khăn tràn ngoài sân.
| Cả làng kéo đến quây quần
| Hỏi khăn còn mấy mươi lần nữa thôi.
|
| Bà cười: "Bốn sọc đủ rồi,
| Thuộc lòng bốn sọc, cuối trời cũng xong.
| Chỉ thương cái nắp long đong:
| Khăn không có cuối, đậy không được nào."
:::

Hai bạn kéo chiếc khăn số $14$ vào nhà, kéo tới mười giờ đêm mới xong. Các con số trong rương đều từ dấu căn mà ra. Nhưng những con số nổi tiếng nhất, con số của đường tròn và con số của sự lớn lên, lại chẳng là nghiệm của phương trình nào như thế. Các tầng của chúng sẽ ra sao?

## Bí mật toán học

> **Số vô tỉ bậc hai** là số vô tỉ $x$ thỏa mãn $Ax^2+Bx+C=0$ với các số nguyên $A,B,C$ không đồng thời bằng $0$. Số ấy có dạng $x=\dfrac{P+\sqrt d}Q$. **Số liên hợp** của $x$ là $x'=\dfrac{P-\sqrt d}Q$.
>
> **Định lý 1 (Euler, Lagrange).** Liên phân số của $x$ tuần hoàn kể từ một tầng nào đó khi và chỉ khi $x$ là số vô tỉ bậc hai.
>
> **Định lý 2 (Galois).** Liên phân số ấy tuần hoàn ngay từ nóc khi và chỉ khi $x$ là số vô tỉ bậc hai với $x>1$ và $-1<x'<0$.
>
> **Căn bậc hai của $d$.** Cho số nguyên $d>0$ không phải số chính phương. Bắt đầu với $P_0=0$, $Q_0=1$ và tính
>
> $$a_k=\left\lfloor\frac{P_k+\sqrt d}{Q_k}\right\rfloor,\quad P_{k+1}=a_kQ_k-P_k,\quad Q_{k+1}=\frac{d-P_{k+1}^2}{Q_k}.$$
>
> Khi đó $\sqrt d=[a_0;\overline{a_1,\dots,a_{n-1},2a_0}]$. Chu kỳ kết thúc ở số $n\ge1$ đầu tiên có $Q_n=1$, và dãy $a_1,\dots,a_{n-1}$ đối xứng.

Cặp dấu $\lfloor\ \rfloor$ chỉ phần nguyên. Vạch ngang trên các số nghĩa là đoạn ấy lặp lại mãi, và đoạn ấy gọi là chu kỳ. Một ví dụ cho Định lý 2 là $\sqrt{14}+3=[\overline{6;1,2,1}]$. Ta đã chứng minh Định lý 1 theo chiều từ hoa văn đến phương trình, và theo chiều kia cho $\sqrt d$, chỉ còn hở hai chỗ. Đây là hai chỗ ấy.

*Hai số luôn nguyên.* Ở mỗi tầng, $Q$ là ước của $d-P^2$, vì $Q$ sinh ra từ chính phép chia ấy. Số $P$ mới là $aQ-P$, nên $d-(aQ-P)^2$ chỉ hơn kém $d-P^2$ một bội của $Q$. Phép chia sau vì thế cũng hết.

*Hai số luôn nhỏ.* Số liên hợp là mặt trái của chiếc khăn. Mặt phải và mặt trái cùng đi qua một phép tính. Ở nóc, mặt trái là $-\sqrt d$. Bớt đi ít nhất $1$ thì được một số dưới $-1$, và lấy $1$ chia cho số đó thì kết quả nằm giữa $-1$ và $0$. Xuống các tầng sau, chuyện ấy lặp lại y nguyên. Thế nên ở dưới nóc, mặt phải luôn lớn hơn $1$, còn mặt trái luôn nằm giữa $-1$ và $0$. Mặt phải cộng mặt trái là $\frac{2P}Q$, mặt phải trừ mặt trái là $\frac{2\sqrt d}Q$, cả hai đều dương, nên $Q>0$ và $P>0$. Mặt trái âm, nên $P<\sqrt d$. Mặt trái lớn hơn $-1$ và mặt phải lớn hơn $1$, nên $\sqrt d-P<Q<\sqrt d+P$.

*Tấm gương.* Gọi $x_k$ là vị khách của tầng $k$, rồi lật ngược mặt trái và đổi dấu: $y_k=-\frac1{x_k'}$. Đó là một số lớn hơn $1$. Từ $x_k=a_k+\frac1{x_{k+1}}$ suy ra $y_{k+1}=a_k+\frac1{y_k}$, nên các số $y$ cho thấy vẫn những tầng ấy, xếp từ dưới lên trên. Hơn nữa, $a_k$ là phần nguyên của $y_{k+1}$, nên trước mỗi chiếc ghế chỉ có đúng một chiếc ghế, và hoa văn bắt đầu ngay dưới nóc. Với $\sqrt d$ ta có $x_1=\frac1{\sqrt d-a_0}$ và $x_n=\sqrt d+a_0$, do đó $y_1=x_n$ và $y_n=x_1$. Tháp của $x_1$ bắt đầu bằng $a_1,a_2,\dots,a_{n-1}$, tháp của $y_n$ bắt đầu bằng $a_{n-1},\dots,a_2,a_1$. Hai tháp ấy là một.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tính mà giữ nguyên dấu căn | Miếng chữ L thành băng: $(\sqrt{14}-3)(\sqrt{14}+3)=5$ | Biết đúng phần dư, ở chỗ máy tính chịu thua |
| Những chiếc ghế | Bốn chiếc ghế cho khách vô tận | Thấy vì sao các tầng phải lặp lại |
| Giới hạn của $P$ và $Q$ | Ba hàng chấm, chỉ bốn chấm nằm trong giới hạn | Thấy vì sao ghế lại ít |
| Từ hoa văn tới con số | Chiếc khăn mất nhãn, $y=2+\frac1{1+\frac1y}$ | Tìm con số ứng với một hoa văn |
| Tấm gương | Vòng hạt có hạt $14$ trên đỉnh | Kiểm tra hoa văn của một căn bậc hai |
| Căn bậc ba của $2$ | Que đan còn cắm trong cuộn len | Nhớ rằng hiểu biết của ta dừng ở đâu |

## Thử nghĩ xem

1. Tìm hoa văn của $\sqrt7$ bằng bảng các vị khách. Phần dư đầu tiên là $\sqrt7-2$, và $(\sqrt7-2)(\sqrt7+2)=3$.
2. Con số nào có ngọn tháp $[4;4,4,4,\dots]$?
3. Có người nói $\sqrt{23}=[4;\overline{1,3,2,8}]$. Làm sao nhìn qua là biết sai?

::: {.answers}
**Lời giải.** 1. Các vị khách là $\frac{\sqrt7+2}3$, $\frac{\sqrt7+1}2$, $\frac{\sqrt7+1}3$ và $\sqrt7+2$, với phần nguyên $1,1,1,4$. Sau đó phần dư lại là $\sqrt7-2$. Vậy $\sqrt7=[2;\overline{1,1,1,4}]$. 2. Từ $y=4+\frac1y$ suy ra $y^2-4y=1$, nên $(y-2)^2=1+4=5$ và $y=2+\sqrt5$. 3. Trước số $8$ là $1,3,2$, đọc ngược lại thành $2,3,1$. Đáng lẽ hai cách đọc phải giống nhau. Hoa văn đúng là $1,3,1,8$.
:::

## Ghi chú lịch sử

**Bài báo đầu tay của một cậu học sinh.** Tháng Tư năm $1829$, tờ *Annales de mathématiques* đăng một bài về liên phân số. Tác giả là Évariste Galois, mười bảy tuổi và còn ngồi ghế nhà trường. Đó là bài báo đầu tiên của ông. Định lý 2 nằm trong bài ấy, cùng với nhận xét rằng mặt trái của chiếc khăn cho thấy hoa văn theo chiều ngược lại. Ông mất năm hai mươi tuổi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Évariste Galois", MacTutor History of Mathematics Archive.*

**Chiếc que trong cuộn len.** Tháp của các căn bậc hai đã được hiểu rõ từ thế kỷ mười tám. Còn tháp của các căn bậc ba thì người ta biết rất ít. Trong một bài báo năm $2005$, Boris Adamczewski và Yann Bugeaud viết rằng gần như chưa biết gì về độ lớn của các tầng ở những con số ấy. Nhiều người phỏng đoán các tầng không bị chặn, vì máy tính đã tính rất nhiều tầng và trông giống như của một con số lấy ngẫu nhiên. Bài báo chứng minh được những điều khác về các ngọn tháp này, còn câu hỏi ấy vẫn để ngỏ.

*Nguồn: B. Adamczewski và Y. Bugeaud, "On the complexity of algebraic numbers II. Continued fractions", Acta Mathematica 195 (2005).*
