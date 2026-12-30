---
title: Hoa văn trong những căn bậc hai
form: 2
quote: "Từ hôm đám cưới tới giờ tôi vẫn mở. Không, cảm ơn, tôi không lạnh."
by: "Cái nắp rương"
---

Chiếc rương là của bà ngoại bác Urradom để lại, và sáu mươi năm nay chưa ai đậy nắp được. Trong rương toàn khăn len. Bà đo được con số nào thì đan cho con số ấy một chiếc khăn. Mỗi tầng tháp là một sọc, tầng ghi số mấy thì sọc rộng bấy nhiêu hàng, một sọc xanh lại một sọc cam. Ngặt nỗi tháp của $\sqrt2$ không có tầng cuối. Khăn của nó vì thế không có sọc cuối, mà bà cụ lại là người đan rất kỹ tính.

Oliver vẫn muốn xem tận mắt đầu kia của một chiếc khăn như vậy. Cậu chọn chiếc đính nhãn $\sqrt{14}$ rồi kéo. Bàn đầy khăn, cậu thả tiếp qua cửa sổ. Khăn đi hết sân, qua nhà kho, vắt qua bức tường cuối vườn, và từ bên ngoài vọng vào tiếng cậu đếm: ba, một, hai, một, sáu, một, hai, một, sáu. Một tiếng sau cậu quay về, vì đã tới giờ cơm tối.

"Cứ thế mãi thôi," cậu báo. Alice nhìn ra cửa sổ, chỗ chiếc khăn vắt trên tường. "Cậu mới đi tới bức tường," cô bé nói. "Làm sao cậu biết phía sau tường nó thế nào?"

## Bảy cái nhãn

Hỏi thế là đúng. Một danh sách không có cuối thì chẳng ai xem hết được. Nhưng trước hết hai bạn lấy thêm vài chiếc khăn trong rương, thấy gì chép nấy.

![Hình 1. Chiếc khăn của căn hai của 14. Sọc đầu là nóc tháp, sau đó hoa văn 1, 2, 1, 6 trở lại hết lần này đến lần khác.](figs/01-vi.svg)

| Nhãn | Nóc | Các tầng bên dưới |
|---|---:|---|
| $\sqrt2$ | $1$ | $2,2,2,2,2,2,\dots$ |
| $\sqrt3$ | $1$ | $1,2,1,2,1,2,\dots$ |
| $\sqrt5$ | $2$ | $4,4,4,4,4,4,\dots$ |
| $\sqrt6$ | $2$ | $2,4,2,4,2,4,\dots$ |
| $\sqrt7$ | $2$ | $1,1,1,4,1,1,1,4,\dots$ |
| $\sqrt8$ | $2$ | $1,4,1,4,1,4,\dots$ |
| $\sqrt{14}$ | $3$ | $1,2,1,6,1,2,1,6,\dots$ |

(Không có nhãn $4$ và nhãn $9$, vì căn của chúng là số nguyên. Chiếc khăn chỉ có hai hàng len thì dùng làm miếng lót nồi, đang treo trong bếp.)

Cả bảy chiếc đều lặp lại. Đó có phải là quy luật không? Alice bấm $\sqrt{14}$ trên chiếc máy tính mười chữ số rồi đi xuống từng tầng. Mười ba tầng dưới nóc đều ổn: $1,2,1,6,1,2,1,6,1,2,1,6,1$. Tới tầng sau, đáng lẽ là $2$ thì máy hiện ra $6$. Khăn đan sai hay máy tính sai? Ở mỗi tầng ta chia cho một phần dư nhỏ, nên cái sai bé tí ở chữ số thứ mười cứ lớn dần, cho tới lúc lớn hơn cả con số của tầng. Dùng chữ số thập phân thì không vượt nổi bức tường. Phải tính mà không đụng đến chữ số nào.

## Con số quay trở lại

Ta đo $\sqrt{14}$ và cứ để nguyên dấu căn. Căn này nằm giữa $3$ và $4$, nên phần nguyên là $3$, phần dư là $\sqrt{14}-3$. Bây giờ phải lấy $1$ chia cho phần dư. Một hình vẽ sẽ giúp ta. Lấy một hình vuông diện tích $14$, cắt bỏ một hình vuông $3$ nhân $3$ ở góc. Còn lại một miếng hình thước thợ diện tích $5$. Cắt miếng ấy một nhát rồi ghép lại, ta được một băng rộng $\sqrt{14}-3$ và dài $\sqrt{14}+3$.

![Hình 2. Phần còn lại của hình vuông xếp thành một băng. Rộng nhân dài bằng 14 trừ 9.](figs/02-vi.svg)

Vậy là $(\sqrt{14}-3)(\sqrt{14}+3)=5$, và từ đó

$$\frac1{\sqrt{14}-3}=\frac{\sqrt{14}+3}5\approx1{,}348.$$

Đây là con số bước vào tầng một. Ta gọi nó là vị khách của tầng ấy. Phần nguyên của khách là $1$, phần dư là $\frac{\sqrt{14}+3}5-1=\frac{\sqrt{14}-2}5$. Ta lại lấy $1$ chia cho phần dư theo cách vừa rồi. Lần này $(\sqrt{14}-2)(\sqrt{14}+2)=10$, và vị khách tiếp theo là $\frac{5(\sqrt{14}+2)}{10}=\frac{\sqrt{14}+2}2$. Cứ thế ta có:

| Tầng | Vị khách | Khoảng | Phần nguyên | Phần dư |
|---:|---|---:|---:|---|
| $0$ | $\sqrt{14}$ | $3{,}742$ | $3$ | $\sqrt{14}-3$ |
| $1$ | $\frac{\sqrt{14}+3}5$ | $1{,}348$ | $1$ | $\frac{\sqrt{14}-2}5$ |
| $2$ | $\frac{\sqrt{14}+2}2$ | $2{,}871$ | $2$ | $\frac{\sqrt{14}-2}2$ |
| $3$ | $\frac{\sqrt{14}+2}5$ | $1{,}148$ | $1$ | $\frac{\sqrt{14}-3}5$ |
| $4$ | $\sqrt{14}+3$ | $6{,}742$ | $6$ | $\sqrt{14}-3$ |

Hãy nhìn phần dư cuối cùng. Nó là $\sqrt{14}-3$, chính là phần dư ở nóc, bằng đúng chứ không phải gần bằng. Vì thế khách của tầng $5$ là khách của tầng $1$, và mọi chuyện đã xảy ra từ tầng $1$ sẽ phải xảy ra lần nữa, rồi lần nữa. Phía sau bức tường, chiếc khăn không được chọn gì cả. Người ta kẻ một vạch trên đoạn lặp lại và viết:

$$\sqrt{14}=[3;\overline{1,2,1,6}].$$

Nhân tiện, ở tầng một triệu có số $6$. Không ai phải leo xuống tận đó để xem.

## Bốn chiếc ghế

Đó mới là một chiếc khăn. Biết đâu với con số khác, phần dư lúc nào cũng mới, mới mãi? Hãy nhìn lại các vị khách. Vị nào cũng có dạng $\frac{\sqrt{14}+P}Q$ với hai số nguyên $P$ và $Q$. Ta hình dung mỗi cặp số như thế có một chiếc ghế, và khách ngồi vào chiếc ghế ghi hai số của mình. Toàn bộ bí mật là ở chỗ ghế có rất ít.

*Hai số luôn nguyên.* Lấy vị khách $\frac{\sqrt{14}+P}Q$ trừ đi phần nguyên $a$. Phần dư là $\frac{\sqrt{14}-P'}Q$ với $P'=aQ-P$. Lấy $1$ chia cho phần dư ấy thì được vị khách mới, có $P'$ ở trên và

$$Q'=\frac{14-P'^2}Q$$

ở dưới. Phép chia này có hết không? $Q$ là ước của $14-P^2$, vì chính nó được tạo ra bằng cách ấy ở tầng trên. Mà $P'$ bằng $-P$ cộng một bội của $Q$, nên $14-P'^2$ chỉ hơn kém $14-P^2$ một bội của $Q$. Vậy chia hết.

*Hai số luôn nhỏ.* Khăn nào cũng có mặt trái. Mặt trái của một vị khách là con số ấy sau khi thay $\sqrt{14}$ bằng $-\sqrt{14}$. Mặt phải và mặt trái cùng đi qua một phép tính. Ở nóc, mặt trái là $-3{,}742$. Bớt đi ít nhất $1$ thì được một số dưới $-1$, và lấy $1$ chia cho số đó thì kết quả nằm giữa $-1$ và $0$. Xuống tầng sau, chuyện ấy lặp lại y nguyên. Vì thế từ tầng một trở đi, mặt phải luôn lớn hơn $1$, còn mặt trái luôn nằm giữa $-1$ và $0$.

![Hình 3. Bốn vị khách trên trục số. Mặt phải lớn hơn 1, mặt trái nằm giữa −1 và 0.](figs/03-vi.svg)

Chỗ còn lại thật chật. Mặt phải cộng mặt trái là $\frac{2P}Q$, mặt phải trừ mặt trái là $\frac{2\sqrt{14}}Q$. Cả hai đều dương, nên $Q$ và $P$ dương. Mặt trái âm, nên $P$ nhỏ hơn $\sqrt{14}$. Mặt phải lớn hơn $1$, nên $Q$ nhỏ hơn $\sqrt{14}+P$. Mặt trái lớn hơn $-1$, nên $Q$ lớn hơn $\sqrt{14}-P$. Vậy $P$ chỉ có thể là $1$, $2$ hoặc $3$:

- $P=1$: $Q$ là ước của $13$ và nằm giữa $2{,}7$ và $4{,}7$. Không có số nào.
- $P=2$: $Q$ là ước của $10$ và nằm giữa $1{,}7$ và $5{,}7$. Đó là $2$ hoặc $5$.
- $P=3$: $Q$ là ước của $5$ và nằm giữa $0{,}7$ và $6{,}7$. Đó là $1$ hoặc $5$.

Khách thì vô tận, ghế thì có bốn chiếc.

*Ghế này biết ghế kế tiếp.* Chỉ cần $P$ và $Q$ là tính ra phần nguyên, phần dư và cặp số tiếp theo. Một chiếc ghế vừa có người ngồi lần thứ hai thì mọi thứ lặp lại.

![Hình 4. Bàn trà của số 14. Trên ghế ghi P và Q, trên mũi tên ghi tầng được đan.](figs/04-vi.svg)

Với một số nguyên dương $d$ bất kỳ không phải số chính phương, ba bước trên vẫn đúng khi thay $\sqrt{14}$ bằng $\sqrt d$. Lúc ấy $P$ nhỏ hơn $\sqrt d$ và $Q$ nhỏ hơn $2\sqrt d$. Vậy có chưa tới $2d$ chiếc ghế, và sau nhiều nhất ngần ấy tầng, hoa văn sẽ quay lại. Có thể vài chiếc ghế bị bỏ trống. Nhưng không thể có khách nào ngồi ngoài số ghế ấy.

::: {.verse}
**Bốn chiếc ghế**

| Bàn trà bốn chiếc ghế,
| Khách vào lần lượt ngồi.
| Lưng ghế nào cũng viết
| Tên ghế kế tiếp thôi.
|
| Bốn vị đầu yên chỗ,
| Kín cả bàn mất rồi.
| Vị thứ năm lẳng lặng
| Lại ghế đầu mà ngồi.
:::

## Chiếc khăn mất nhãn

Dưới đáy rương có một chiếc khăn bị mối nhấm mất nhãn. Các sọc của nó là $2,1,2,1,2,1$ và cứ thế. Khăn này của con số nào? Alice gọi số ấy là $y$. Cắt đi hai sọc đầu, chiếc khăn trông vẫn y như cũ. Vậy bên dưới hai tầng đầu lại là nguyên cả ngọn tháp:

$$y=2+\frac1{1+\frac1y}.$$

![Hình 5. Bên dưới hai tầng đầu của ngọn tháp là chính ngọn tháp ấy.](figs/05-vi.svg)

Phân số ở dưới bằng $\frac y{y+1}$. Nhân cả hai vế với $y+1$, ta được $y^2+y=2y+2+y$, tức là $y^2=2y+2$. Nghiệm dương là $y=1+\sqrt3$. Alice viết cho khăn một cái nhãn mới.

Hoa văn nào cũng làm được như vậy. Dù cắt bao nhiêu sọc, $y$ vẫn đứng ở cả tử lẫn mẫu của một phân số với các hệ số nguyên, và khử mẫu đi thì còn lại một phương trình có $y^2$. Nếu trước hoa văn có thêm vài sọc khác thì cũng không sao, vì chúng cũng chỉ là phép tính với số nguyên. Tóm lại, một ngọn tháp lặp lại luôn thuộc về một con số giải được một phương trình bậc hai và không phải là phân số. Con số như thế gọi là số vô tỉ bậc hai. Nó có dạng $\frac{P+\sqrt d}Q$.

Chiều ngược lại cũng đúng cho mọi số loại này: tháp của chúng sớm muộn gì cũng lặp lại. Chứng minh vẫn là chuyện những chiếc ghế, chỉ khác là mặt trái có thể đi lạc qua vài tầng rồi mới rơi vào chỗ giữa $-1$ và $0$. Rằng cuối cùng nó nhất định rơi vào đó, ta tạm tin.

## Đọc xuôi, đọc ngược

Bây giờ hãy ngắm các chiếc khăn như ngắm đồ thêu. Hoa văn của chúng có gì chung?

| Căn | Nóc | Hoa văn | Độ dài |
|---|---:|---|---:|
| $\sqrt{13}$ | $3$ | $1,1,1,1,6$ | $5$ |
| $\sqrt{14}$ | $3$ | $1,2,1,6$ | $4$ |
| $\sqrt{19}$ | $4$ | $2,1,3,1,2,8$ | $6$ |
| $\sqrt{61}$ | $7$ | $1,4,3,1,2,2,1,3,4,1,14$ | $11$ |
| $\sqrt{62}$ | $7$ | $1,6,1,14$ | $4$ |
| $\sqrt{63}$ | $7$ | $1,14$ | $2$ |

Hoa văn bắt đầu ngay dưới nóc. Số cuối của nó gấp đôi số ở nóc. Phần đứng trước số cuối thì đọc xuôi hay đọc ngược đều như nhau. Riêng độ dài thì nhảy lung tung: $61$ cần mười một sọc, $63$ chỉ cần hai.

![Hình 6. Hoa văn của căn hai của 61 xâu thành một vòng hạt. Nửa trái là ảnh trong gương của nửa phải.](figs/06-vi.svg)

Tấm gương ấy đến từ hai quy tắc nhỏ. Từ ghế này sang ghế kế tiếp, ta có $P+P'=aQ$ và $QQ'=d-P'^2$. Đi vòng quanh bàn theo chiều ngược lại thì $P$ và $P'$ đổi chỗ cho nhau, $Q$ và $Q'$ cũng vậy, và hai quy tắc vẫn nói y như trước. Phần nguyên $a$ cũng giữ nguyên, vì $\frac{\sqrt d+P'}Q$ bằng $a$ cộng một mẩu nhỏ hơn $1$ (mẩu ấy là mặt trái bỏ dấu trừ). Vậy đường về theo đúng luật của đường đi.

Giờ hãy nhìn chiếc ghế có $Q=1$. Ở đó $P$ phải kém $\sqrt d$ chưa tới $1$, nên $P$ chính là số ở nóc. Khách của ghế này là $\sqrt d$ cộng số ở nóc, phần nguyên gấp đôi nóc, còn phần dư đúng bằng phần dư ở nóc. Vì thế ghế này khép lại hoa văn. Từ đó đi xuôi hay đi ngược, ta khởi hành với cùng những con số và cùng những quy tắc, nên gặp cùng những tầng. Với số $14$, các số $Q$ lần lượt là $1,5,2,5,1$.

## Chiếc khăn đan dở

Có một chiếc que đan còn cắm trong cuộn len, trên nhãn ghi $\sqrt[3]2$, con số mà lập phương lên thì được $2$. Các sọc là $1,3,1,5,1,1,4,1,1,8,1,14,1,10,2,1,4,12$, và chẳng thấy hoa văn nào.

![Hình 7. Ba mươi sáu tầng đầu của căn bậc ba của 2. Tầng cuối là 534, không vừa khung hình.](figs/07-vi.svg)

Chiếc khăn này không thể lặp lại. Tháp lặp lại thì phải thuộc về một phương trình bậc hai, mà căn bậc ba của $2$ không giải được phương trình bậc hai nào có hệ số nguyên (điều này ta cũng tạm tin). Ở đây không có những chiếc ghế ghi hai số. Vậy có trật tự nào khác không? Các tầng có mãi ở dưới một mức nào đó không, hay sẽ có những tầng lớn mãi lên? Chưa ai biết. Bà cụ dừng tay ở tầng $35$, tầng mang số $534$. Nghe kể rằng bà đặt que xuống, nhìn cuộn len một lúc, rồi đi pha trà.

## Con đường đã đi

![Hình 8. Từ chiếc khăn thả qua cửa sổ đến tấm gương trong hoa văn.](figs/08-vi.svg)

Một ngọn tháp không có đáy vẫn có thể biết trọn, nếu khách của nó chỉ có một số ghế hữu hạn. Những con số giải được phương trình bậc hai thì được như vậy, và chỉ những con số ấy thôi.

::: {.verse}
**Chiếc khăn số mười bốn**

| Một, hai, một, sáu, bà đan,
| Khăn qua cửa sổ, khăn tràn ngoài sân.
| Xóm giềng kéo đến xa gần
| Hỏi khăn còn mấy mươi lần nữa thôi.
|
| Bà cười: "Bốn sọc đủ rồi,
| Thuộc bốn sọc ấy, cuối trời cũng thông.
| Chỉ thương cái nắp rương hồng:
| Khăn không có cuối, đậy không được nào."
:::

Hai bạn kéo chiếc khăn số $14$ vào nhà, kéo tới mười giờ đêm mới xong. Con số nào trong rương cũng là một căn số. Nhưng những con số nổi tiếng nhất, con số của đường tròn và con số của sự lớn lên, lại chẳng phải căn số gì cả. Các tầng của chúng sẽ ra sao?

## Bí mật toán học

> **Số vô tỉ bậc hai** là số vô tỉ $x$ thỏa mãn $Ax^2+Bx+C=0$ với các số nguyên $A,B,C$ không đồng thời bằng $0$. Nó có dạng $x=\dfrac{P+\sqrt d}Q$. **Số liên hợp** của nó là $x'=\dfrac{P-\sqrt d}Q$.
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

Cặp dấu $\lfloor\ \rfloor$ chỉ phần nguyên. Vạch ngang trên các số nghĩa là đoạn ấy lặp lại mãi, và đoạn ấy gọi là chu kỳ. Số liên hợp là mặt trái của chiếc khăn. Một ví dụ cho Định lý 2 là $\sqrt{14}+3=[\overline{6;1,2,1}]$. Số $\sqrt{14}$ thì không, vì mặt trái của nó là $-3{,}742$. Ta đã chứng minh Định lý 1 cho tháp của $\sqrt d$ và theo chiều từ hoa văn đến phương trình.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tính mà giữ nguyên dấu căn | Miếng thước thợ thành băng: $(\sqrt{14}-3)(\sqrt{14}+3)=5$ | Biết đúng phần dư, ở chỗ máy tính chịu thua |
| Những chiếc ghế | Bốn chiếc ghế cho khách vô tận | Thấy vì sao các tầng phải lặp lại |
| Mặt trái của một số | Mặt sau chiếc khăn, nằm giữa $-1$ và $0$ | Thấy vì sao ghế lại ít |
| Từ hoa văn tới con số | Chiếc khăn mất nhãn, $y=2+\frac1{1+\frac1y}$ | Tìm con số ứng với một hoa văn |
| Tấm gương | Vòng hạt có hạt $14$ trên đỉnh | Kiểm tra hoa văn của một căn số |
| Căn bậc ba của $2$ | Que đan còn cắm trong cuộn len | Nhớ rằng hiểu biết của ta dừng ở đâu |

## Thử nghĩ xem

1. Tìm hoa văn của $\sqrt7$ bằng bảng các vị khách. Phần dư đầu tiên là $\sqrt7-2$, và $(\sqrt7-2)(\sqrt7+2)=3$.
2. Con số nào có ngọn tháp $[4;4,4,4,\dots]$?
3. Có người nói $\sqrt{23}=[4;\overline{1,3,2,8}]$. Làm sao nhìn qua là biết sai?

::: {.answers}
**Lời giải.** 1. Các vị khách là $\frac{\sqrt7+2}3$, $\frac{\sqrt7+1}2$, $\frac{\sqrt7+1}3$ và $\sqrt7+2$, với phần nguyên $1,1,1,4$. Sau đó phần dư lại là $\sqrt7-2$. Vậy $\sqrt7=[2;\overline{1,1,1,4}]$. 2. Từ $y=4+\frac1y$ suy ra $y^2=4y+1$, nên $y=2+\sqrt5$. 3. Trước số $8$ là $1,3,2$, đọc ngược lại thành $2,3,1$. Đáng lẽ hai cách đọc phải giống nhau. Hoa văn đúng là $1,3,1,8$.
:::

## Ghi chú lịch sử

**Bài báo đầu tay của một cậu học sinh.** Tháng Tư năm $1829$, tờ *Annales de mathématiques* đăng một bài về liên phân số. Tác giả là Évariste Galois, mười bảy tuổi và còn ngồi ghế nhà trường. Đó là bài báo đầu tiên của ông. Định lý 2 nằm trong bài ấy, cùng với nhận xét rằng mặt trái của chiếc khăn cho thấy hoa văn theo chiều ngược lại. Ông mất năm hai mươi tuổi. Người đời nhớ ông vì chuyện khác, lý thuyết cho biết phương trình nào giải được bằng căn thức. Nhưng ở đó ông cũng xem các nghiệm của một phương trình đổi chỗ cho nhau ra sao, như mặt phải và mặt trái ở đây.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Évariste Galois", MacTutor History of Mathematics Archive.*

**Chiếc que trong cuộn len.** Tháp của các căn bậc hai đã được hiểu rõ từ thế kỷ mười tám. Còn tháp của các căn bậc ba thì người ta biết rất ít. Trong một bài báo năm $2005$, Boris Adamczewski và Yann Bugeaud viết rằng gần như chưa biết gì về độ lớn của các tầng ở những con số ấy. Nhiều người phỏng đoán các tầng không bị chặn, vì máy tính đã tính rất nhiều tầng và trông chúng giống như của một con số lấy ngẫu nhiên. Bài báo chứng minh được những điều khác về các ngọn tháp này, còn câu hỏi ấy vẫn để ngỏ. Chiếc khăn vẫn đang chờ người đan.

*Nguồn: B. Adamczewski và Y. Bugeaud, "On the complexity of algebraic numbers II. Continued fractions", Acta Mathematica 195 (2005).*
