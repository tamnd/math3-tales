---
title: Những cọc hàng rào
form: 2
quote: "Tôi có dời gì đâu. Tôi chỉ cắm lại cho gọn thôi."
by: "Người của Sở Đường Bộ, sau khi cắm xong hàng cọc thứ hai"
---

Người của Sở Đường Bộ đã dọn cho gọn đến hai lần. Lần đầu ông cắm cọc đỏ ở mét thứ $0$, $50$ và $100$ tính từ cổng. Rồi ông cắm thêm một hàng cọc trắng ở mét thứ $0$, $20$, $80$ và $100$. Cọc đỏ thì ông để nguyên. Thế là dọc đường có hai hàng cọc. Alice đặt ván theo hàng đỏ, còn bà Rood trải vải theo hàng trắng.

Giáo sư Abel nhìn hết hàng này sang hàng kia, tay giữ chặt cái ví. Ông định mua một cánh đồng có một cạnh là dòng sông, và ông trả tiền theo ván. Ván là hình chữ nhật bắt đầu từ đường và nằm trọn trên cỏ. Vải là hình chữ nhật trùm kín cả dải đất, một góc thõng xuống sông. Từ trước đến giờ ván cộng lại lúc nào cũng ít hơn vải. Nhưng từ trước đến giờ hai bên vẫn dùng chung một hàng cọc. Liệu ván của hàng cọc này có thể nhiều hơn vải của hàng cọc kia không?

## Hai hàng cọc, hai tổng

Ở cánh đồng này, chỗ cách cổng $x$ mét thì đất sâu $20+\frac{x^2}{100}$ mét, đo từ đường ra tới nước. Càng đi xa cổng, đất chỉ càng sâu thêm. Vì vậy tấm ván sâu bằng dải đất ở cọc bên trái, còn tấm vải sâu bằng dải đất ở cọc bên phải.

| Số mét tính từ cổng | 0 | 20 | 50 | 80 | 100 |
|---|---:|---:|---:|---:|---:|
| Chiều sâu, mét | 20 | 24 | 45 | 84 | 120 |

Hàng cọc đỏ chia cánh đồng thành hai dải, mỗi dải rộng $50$ mét. Ván của Alice che được

$$50\cdot20+50\cdot45=3250$$

mét vuông. Hàng cọc trắng cho ba dải rộng $20$, $60$ và $20$ mét. Vải của bà Rood che

$$20\cdot24+60\cdot84+20\cdot120=7920.$$

![Hình 1. Bên trái là hai tấm ván của Alice theo cọc đỏ, bên phải là ba tấm vải của bà Rood theo cọc trắng. Không dải nào bên trái có dải tương ứng ở bên phải.](figs/01-vi.svg)

Lần này ván ít hơn thật. Nhưng một lần đâu phải là mọi lần, mà nhìn hình thì cũng khó nói thêm được gì. Tấm ván thứ hai của Alice nằm một phần dưới tấm vải này, một phần dưới tấm vải kia, nên không thể đem ra so từng cặp.

Một hàng cọc hữu hạn, đi từ đầu này đến đầu kia con đường, gọi là một **phân hoạch**. Các dải rộng hẹp thế nào cũng được. Mọi tấm ván của một phân hoạch cộng lại cho **tổng dưới**, mọi tấm vải cộng lại cho **tổng trên**. Vậy câu hỏi của giáo sư là: tổng dưới của phân hoạch này có thể lớn hơn tổng trên của phân hoạch kia không?

Oliver trả lời được ngay. Ván nằm trong cánh đồng, cánh đồng nằm dưới vải, thế thì diện tích cánh đồng đứng chắn ở giữa rồi còn gì. Bà Rood lắc đầu. "Cánh đồng này có diện tích hay không thì tôi đang phải đi tìm đây," bà nói. Bà nói đúng. Chuyện một cánh đồng có cạnh cong mà vẫn có diện tích, cho tới giờ ta mới chỉ tin sẵn. Ta cần một lý do chỉ dùng đến hình chữ nhật thôi.

## Chỗ nông nhất

Trước hết phải biết ván là gì khi đất không chỉ có sâu thêm. Bên kia đường có một khu vườn dài $60$ mét, hàng giậu sau vườn uốn như cánh cung. Hai đầu vườn sâu $0$ mét, chính giữa sâu $9$ mét. Ở chỗ cách đầu bên trái $x$ mét, vườn sâu $\frac{x(60-x)}{100}$ mét. Ta cắm cọc ở $0$, $20$, $40$ và $60$.

| Dải | Ở cọc trái | Ở cọc phải | Chỗ nông nhất | Chỗ sâu nhất |
|---|---:|---:|---:|---:|
| 0 đến 20 | 0 | 8 | 0 | 8 |
| 20 đến 40 | 8 | 8 | 8 | 9 |
| 40 đến 60 | 8 | 0 | 0 | 8 |

Dải giữa sâu $8$ mét ở cả hai cọc. Nếu trải một tấm vải $8$ mét thì vẫn hở ra một chỏm vườn, vì quãng giữa hai cọc có chỗ sâu tới $9$ mét. Vậy muốn biết vải phải dài bao nhiêu thì phải xem cả dải, chứ xem hai cây cọc là chưa đủ. Vải vươn tới chỗ sâu nhất, chỗ ấy ở đâu cũng mặc. Ván thì dừng ở chỗ nông nhất.

![Hình 2. Khu vườn chia thành ba dải. Chỗ sâu nhất của dải giữa nằm giữa hai cọc, và tấm vải phải vươn tới đó.](figs/02-vi.svg)

Có khi một dải chẳng có chỗ nào nông nhất. Cách đầu vườn một mét, vườn sâu $59$ xentimét. Cách một đề-xi-mét thì sâu khoảng $6$ xentimét, cách một xentimét thì sâu khoảng $6$ milimét. Nhưng ở đúng đầu vườn lại có một hàng rào dài một mét. Trên bản vẽ, hàng rào là một đường kẻ không có bề rộng, nên tại đúng mét thứ $60$, bản vẽ ghi: một mét. Dải này nông nhất ở đâu? Không phải ở hàng rào. Mà ở chỗ khác cũng không phải, vì nhích lại gần hàng rào một chút thì còn nông hơn. Dù vậy vẫn có một số lớn nhất mà không chiều sâu nào xuống dưới được, ở đây là $0$. Tấm ván lấy số ấy làm chiều sâu. Cũng như thế, tấm vải lấy số bé nhất mà không chiều sâu nào vượt qua.

![Hình 3. Đầu khu vườn phóng to. Chiều sâu gần 0 bao nhiêu cũng được, mà đúng ở đầu vườn lại là một mét. Không chỗ nào sâu 0 mét, thế mà tấm ván vẫn phải lấy số 0.](figs/03-vi.svg)

Ở Chương 1, hai số ấy có tên là cận dưới đúng và cận trên đúng, và chương ấy cũng cho biết khi nào thì có chúng: chiều sâu phải luôn nằm giữa hai số cố định. Khi ấy ta nói chiều sâu **bị chặn**. Đất của ta thì bị chặn. Từ đây trở đi, hễ nói "chỗ nông nhất" là ta nói đến số ấy, kể cả khi chẳng có chỗ nào sâu đúng bằng nó.

## Thêm một cây cọc

Bây giờ trở lại cánh đồng, vào dải đỏ từ $50$ đến $100$. Ván ở đây sâu $45$ mét, vải sâu $120$ mét. Có người đóng thêm một cây cọc ở $80$. Cây cọc cắt cả ván lẫn vải làm hai phần.

| Dải từ 50 đến 100 | Phần trái, rộng 30 | Phần phải, rộng 20 | Cộng lại |
|---|---:|---:|---:|
| Ván lúc trước | 1350 | 900 | 2250 |
| Ván lúc sau | 1350 | 1680 | 3030 |
| Vải lúc trước | 3600 | 2400 | 6000 |
| Vải lúc sau | 2520 | 2400 | 4920 |

Bên trái cọc mới, ván vẫn sâu $45$ mét. Bên phải, chỗ nông nhất bây giờ đã sâu $84$ mét, nên ván ở đó thêm được $20\cdot39=780$ mét vuông. Vải thì ngược lại: bên phải giữ nguyên, bên trái được cắt từ $120$ mét xuống còn $84$ mét, tức là bớt $30\cdot36=1080$ mét vuông.

![Hình 4. Cọc mới ở mét 80. Tấm ván bên phải dài ra, tấm vải bên trái ngắn lại, những chỗ khác giữ nguyên.](figs/04-vi.svg)

Chuyện này không phải chỉ con sông của ta mới có. Bạn gọi mười đứa trẻ lại, ghi chiều cao của đứa thấp nhất, rồi cho năm đứa về. Đứa thấp nhất trong số còn lại có thể vẫn là đứa cũ, có thể là một đứa cao hơn, chứ không bao giờ là một đứa thấp hơn. Một phần của dải thì có ít chỗ hơn cả dải, nên chỗ nông nhất của phần ấy ít nhất cũng sâu bằng trước, còn chỗ sâu nhất thì nhiều nhất cũng chỉ sâu bằng trước. Vậy **thêm một cây cọc thì tổng dưới không bao giờ giảm, tổng trên không bao giờ tăng.** Đóng thêm mười cây, hết cây này đến cây khác, thì điều ấy đúng cả mười lần.

Nhưng phải là *thêm* cọc. Một hàng cọc mới, chỉ được cái đông hơn, có khi lại tệ hơn. Hàng $0$, $5$, $10$, $100$ hơn hàng đỏ một cọc, thế mà ván chỉ che được $2091{,}25$ mét vuông, không được $3250$. Hàng ấy chăm chút quãng gần cổng, nơi chiều sâu hầu như không đổi, rồi bỏ mặc một dải rộng $90$ mét ở nơi chiều sâu đổi nhiều nhất.

![Hình 5. Bốn cọc không phải lúc nào cũng hơn ba cọc. Hai trong bốn cọc này đứng gần cổng, và tấm ván cuối cùng bỏ trống một khoảng lớn của cánh đồng.](figs/05-vi.svg)

## Hàng cọc thứ ba

"Thế rốt cuộc tôi nhổ hàng nào đây?" người của Sở Đường Bộ hỏi. Cứ thấy hai hàng cọc là ông không chịu được. Bà Rood giơ tay định chỉ, rồi lại hạ tay xuống. Chẳng phải nhổ hàng nào cả. Cọc đỏ và cọc trắng gộp lại cũng là một hàng, đứng ở mét thứ $0$, $20$, $50$, $80$ và $100$. Hàng cọc thứ ba ấy vẫn đứng ngay trước mắt mọi người từ nãy.

Từ hàng đỏ, đóng thêm cọc ở $20$ và $80$ thì được hàng thứ ba. Từ hàng trắng, đóng thêm cọc ở $50$ thì cũng được chính hàng ấy. Vậy nhìn từ phía nào ta cũng biết được một điều về hàng thứ ba. Nối hai phía lại thì chỉ cần nhớ: trong cùng một dải, chỗ nông nhất không sâu hơn chỗ sâu nhất.

| Phân hoạch | Các cọc | Tổng dưới | Tổng trên |
|---|---|---:|---:|
| đỏ | 0; 50; 100 | 3250 | 8250 |
| trắng | 0; 20; 80; 100 | 3520 | 7920 |
| cả đỏ lẫn trắng | 0; 20; 50; 80; 100 | 4150 | 6750 |

Ta đi từ ván của Alice theo hàng đỏ. Thêm các cọc trắng vào thì ván không ít đi. Vẫn các dải ấy, đổi ván lấy vải thì số cũng không nhỏ đi. Bước cuối cùng đi ngược, từ hàng gồm mọi cọc về hàng trắng. Hàng trắng thêm cọc ở $50$ thì thành hàng gồm mọi cọc, mà thêm cọc thì vải không bao giờ nhiều lên. Vậy khi chưa có cọc ấy, vải của hàng trắng ít nhất cũng bằng chừng này. Thế là ta đã đi từ ván của Alice sang tới vải của bà Rood:

$$3250\le4150\le6750\le7920.$$

![Hình 6. Cả năm cọc gộp lại. Ván ở đây ít nhất cũng bằng ván của Alice, vải ở đây nhiều nhất cũng chỉ bằng vải của bà Rood, và tấm ván nào cũng có tấm vải của riêng mình.](figs/06-vi.svg)

Trong ba bước ấy, không bước nào hỏi cọc đứng ở đâu, có bao nhiêu cọc, hay sông chảy ra sao, miễn là chiều sâu bị chặn. Vậy với hai phân hoạch bất kỳ, điều này luôn đúng: **không tổng dưới nào lớn hơn bất cứ tổng trên nào.** Mà ta chưa phải nhắc đến hai chữ diện tích.

Với người đo đất thì điều này có ích. Hôm nay bà đo theo hàng cọc này, mai đo theo hàng cọc khác, rồi giữ lại tổng dưới lớn nhất và tổng trên bé nhất trong mọi ngày. Miễn là bà không đo sai, số thứ nhất chẳng bao giờ lớn hơn số thứ hai. Giáo sư cất ví vào túi, tạm thời thế đã.

::: {.verse}
**Ông Sở Đường Bộ**

| Hàng đầu cọc đỏ đứng ngay,
| hàng sau cọc trắng, ông bày thêm ra.
| "Hai hàng trông rối quá mà,
| nhổ đi một dãy cho ta khỏi phiền!"
|
| Ván theo cọc đỏ nằm yên,
| vải theo cọc trắng thõng bên dòng dài.
| Tìm đôi dải khớp, tìm hoài,
| so đi so lại, vẫn hai hàng rời.
|
| Bà Rood: "Cứ để vậy thôi,
| đỏ chung với trắng, ta coi là xong."
| Dù theo hàng cọc nào đong,
| ván gom cả lại, vải không kém gì.
:::

## Con đường đã đi

![Hình 7. Muốn đi từ ván của hàng này sang vải của hàng kia thì phải đi qua hàng gồm mọi cọc. Bước đầu thêm cọc, bước cuối bớt cọc, còn bước ở giữa so ván với vải trong từng dải.](figs/07-vi.svg)

Tối hôm ấy bà Rood kẻ một đường thẳng để ghi giá. Tổng dưới nào nghĩ ra được bà chấm một chấm cam, tổng trên nào nghĩ ra được bà chấm một chấm xanh, và mọi chấm cam đều nằm bên trái mọi chấm xanh. Khi nào hai cái giá bằng nhau thì bà mới ký giấy. Nhưng ở cánh đồng này không hàng cọc nào làm cho hai giá bằng nhau được, vì tấm vải cuối cùng lúc nào cũng thõng xuống nước. Không bao giờ bằng nhau thì làm sao mà gặp nhau?

## Bí mật toán học

> **Tổng dưới và tổng trên.** Cho $f$ là hàm số bị chặn trên $[a;b]$. Một **phân hoạch** $P$ là một dãy hữu hạn các điểm $a=x_0<x_1<\dots<x_n=b$. Trên đoạn từ $x_{k-1}$ đến $x_k$, gọi $m_k$ là cận dưới đúng và $M_k$ là cận trên đúng của các giá trị của $f$. Khi đó
>
> $$L(f,P)=\sum_{k=1}^n m_k\,(x_k-x_{k-1}),\qquad U(f,P)=\sum_{k=1}^n M_k\,(x_k-x_{k-1}).$$
>
> **Thêm điểm.** Nếu $P'$ có mọi điểm của $P$ và có thể có thêm điểm khác, ta gọi $P'$ là một phân hoạch **mịn hơn** $P$, và
>
> $$L(f,P)\le L(f,P')\le U(f,P')\le U(f,P).$$
>
> **Hai phân hoạch bất kỳ.** Với mọi phân hoạch $P$ và $Q$ của $[a;b]$,
>
> $$L(f,P)\le U(f,Q).$$

Cách đọc các ký hiệu: $\sum$ nghĩa là "cộng lại với $k$ từ $1$ đến $n$". Cận dưới đúng là số lớn nhất mà không giá trị nào xuống thấp hơn, cận trên đúng là số bé nhất mà không giá trị nào vượt qua. $L(f,P)$ là tổng dưới của $f$ theo phân hoạch $P$, $U(f,P)$ là tổng trên. $P\cup Q$ là dãy gồm mọi điểm của $P$ và của $Q$.

Chứng minh dòng cuối cùng chính là hàng cọc thứ ba. Đặt $R=P\cup Q$ thì $L(f,P)\le L(f,R)\le U(f,R)\le U(f,Q)$, vì $R$ mịn hơn cả $P$ lẫn $Q$.

Một ví dụ mà hàm số giảm rồi mới tăng là $f(x)=x^2$ trên $[-1;2]$ với các điểm $-1$, $0$, $1$, $2$. Trên hai đoạn đầu, giá trị nằm giữa $0$ và $1$, trên đoạn cuối nằm giữa $1$ và $4$. Vậy tổng dưới là $0+0+1=1$, tổng trên là $1+1+4=6$. Nếu $m$ và $M$ là cận dưới đúng và cận trên đúng trên cả $[a;b]$ thì mọi tổng dưới và mọi tổng trên đều nằm giữa $m(b-a)$ và $M(b-a)$. Chỗ nào $f$ âm thì "tấm ván" ở đó tính với dấu trừ. Các chứng minh không phải sửa gì.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân hoạch | Một hàng cọc, dải rộng dải hẹp | Chia con đường theo ý mình |
| Tổng dưới, tổng trên | Mọi tấm ván, mọi tấm vải | Hai số đo chỉ cần đến hình chữ nhật |
| Cận dưới đúng | Dải đất tìm mãi không ra chỗ nông nhất | Gặp trường hợp lạ, tấm ván vẫn có chiều sâu |
| Phân hoạch mịn hơn | Thêm cọc mới, cọc cũ vẫn đứng | Hai tổng chỉ có thể xích lại gần nhau |
| Gộp hai phân hoạch | Cọc đỏ và cọc trắng thành một hàng | So hai lần đo không có dải nào chung |

## Thử nghĩ xem

1. Một lối đi rộng $3-x$ mét ở vị trí $x$, với $x$ từ $0$ đến $2$. Hãy tính tổng dưới và tổng trên khi cọc ở $0$, $\frac12$, $2$. Rồi thêm một cọc ở $1$. Tổng nào thay đổi?
2. Có khi nào thêm một cây cọc mà cả hai tổng vẫn y nguyên không? Bạn hãy nghĩ đến một mảnh đất có mép thẳng.
3. Một phân hoạch có cọc ở $0$, $\frac12$, $1$, phân hoạch kia có cọc ở $0$, $\frac13$, $1$. Muốn so hai phân hoạch này thì dùng phân hoạch nào, và phân hoạch ấy có mấy dải?

::: {.answers}
**Lời giải.** 1. Lối đi hẹp dần, nên ván lấy bề rộng ở cọc bên phải, vải lấy bề rộng ở cọc bên trái. Tổng dưới là $\frac12\cdot2{,}5+\frac32\cdot1=2{,}75$, tổng trên là $\frac12\cdot3+\frac32\cdot2{,}5=5{,}25$. Thêm cọc ở $1$ thì được $3{,}25$ và $4{,}75$, vậy cả hai tổng đều thay đổi. 2. Có. Nếu chỗ nào đất cũng sâu như nhau thì trong mỗi dải, chỗ nông nhất và chỗ sâu nhất bằng nhau, thêm cọc nào cũng không đổi gì. 3. Dùng phân hoạch gồm mọi cọc: $0$, $\frac13$, $\frac12$, $1$. Phân hoạch này có ba dải.
:::

## Ghi chú lịch sử

**Người dùng cả hai tổng.** Gaston Darboux sinh năm 1842 ở Nîmes, trong một ngôi nhà sửa lại từ nhà nguyện cũ của nhà thờ lớn. Giấy khai sinh ghi ông ra đời lúc một giờ sáng ngày 14 tháng 8. Còn ông thì suốt đời bảo rằng lúc ấy là nửa đêm. Ông đứng đầu kỳ thi vào của cả hai trường lớn ở Paris. Năm 1875 ông công bố cách nhìn của mình về tích phân của Riemann. Cách ấy dùng tổng dưới và tổng trên, và hàm số khả tích nếu hiệu của hai tổng tiến về $0$ khi các đoạn chia nhỏ dần.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jean Gaston Darboux", MacTutor History of Mathematics Archive.*
