---
title: Cánh đồng cắt ra đem bán
form: 2
quote: "Phần của tôi nhỏ hơn. Cứ nghe tiếng mấy con ngỗng là tôi biết."
by: "Người em trong hai chị em, khi chưa ai đo đạc gì"
---

Giáo sư Abel đã mua cả một cánh đồng để ra ngoài trời mà suy nghĩ, và sang tuần thứ hai thì ông nhận ra mình chỉ nghĩ ở đúng một khoảnh, từ mét thứ ba mươi đến mét thứ sáu mươi. Ông giữ lại khoảnh ấy. Phần còn lại ông bằng lòng bán theo đúng giá ông đã mua, $3$ đồng vàng cho $100$ mét vuông. Ông thợ làm bánh lấy ba mươi mét đầu để trồng lúa mạch đen. Bốn mươi mét cuối về tay hai chị em nuôi ngỗng, đã nhiều năm nay chẳng đồng ý với nhau chuyện gì.

Cả cánh đồng giá $160$ đồng vàng. Diện tích của nó là $5333\frac13$ mét vuông, và đó là số duy nhất mà không hàng ván nào ở trong vượt qua, cũng không hàng vải nào ở ngoài cho số thấp hơn. Số ấy gọi là tích phân của chiều sâu. Bây giờ thì có nhiều mảnh với nhiều hàng rào, và giáo sư lo rằng cứ mỗi nhát cắt lại hụt đi một ít đất. Diện tích các mảnh cộng lại có bằng diện tích cả cánh đồng không? Điều ông muốn biết có tên là **tính cộng tính**, và câu trả lời đã nằm sẵn ở hàng cọc trên đồng.

![Hình 1. Cánh đồng với hai nhát cắt. Ông thợ làm bánh lấy ba mươi mét đầu, giáo sư giữ ba mươi mét tiếp theo, hai chị em nhận bốn mươi mét cuối.](figs/01-vi.svg)

## Thêm một cái cọc

Hàng cọc cũ cắm ở $0,20,40,60,80$ và $100$ mét. Ở $60$ đã có cọc, nhưng nhát cắt ở $30$ thì đi qua giữa một dải. Bà Rood bèn đóng thêm một cọc vào đó. Từ chuyện những cọc hàng rào ta đã biết: thêm cọc thì ván không bao giờ ít đi, vải không bao giờ nhiều lên. Ở dải này, ván tăng từ $480$ lên $530$ mét vuông, vải giảm từ $720$ xuống $650$.

![Hình 2. Dải từ 20 đến 40 trước và sau khi thêm cọc ở 30. Bây giờ mỗi tấm ván, mỗi tấm vải chỉ thuộc về một người mua.](figs/02-vi.svg)

Giờ thì không tấm ván, tấm vải nào nằm vắt qua nhát cắt nữa. Tấm nào cũng thuộc về đúng một người mua. Vậy Alice chỉ việc xếp chúng thành ba đống, chẳng phải đo lại gì.

| Mảnh | Ván | Vải | Phần còn ngờ |
|---|---:|---:|---:|
| 0 đến 30, ông thợ làm bánh | 640 | 770 | 130 |
| 30 đến 60, giáo sư | 1010 | 1480 | 470 |
| 60 đến 100, hai chị em | 2800 | 4080 | 1280 |
| cả cánh đồng | 4450 | 6330 | 1880 |

Cột nào cộng lại cũng khớp, và phải khớp thôi. Dòng cuối chính là ba đống dồn lại với nhau như cũ. Hàng cọc nào có cọc ở mỗi nhát cắt cũng đều như thế.

Bảng này cho ta biết hai điều. Thứ nhất, mỗi mảnh có diện tích của riêng mình. Phần còn ngờ của một mảnh không bao giờ lớn hơn phần còn ngờ của cả cánh đồng, vì ba phần cộng lại thành phần chung, mà không phần nào âm. Ai thắng cược cho cả cánh đồng thì cũng thắng cho từng mảnh. Thứ hai, với mọi hàng cọc như thế, ba diện tích cộng lại nằm giữa ván và vải của cả cánh đồng. Còn hàng cọc thiếu cọc ở nhát cắt thì sao? Ta cắm thêm cọc còn thiếu vào. Khi ấy ván không ít đi, vải không nhiều lên, nên ba diện tích cộng lại cũng nằm giữa ván và vải lúc trước. Nhưng chỉ có một số duy nhất nằm giữa mọi tấm ván và mọi tấm vải, đó là diện tích cả cánh đồng. Vậy ba diện tích cộng lại đúng bằng số ấy.

$$690+1230+3413\tfrac13=5333\tfrac13.$$

Các số này lấy từ mẹo với hình lập phương ở truyện đầu. Tính đến chỗ $x$, cánh đồng gồm một hình chữ nhật $20x$ mét vuông và một góc cong, mà góc cong là một phần ba cái hộp của nó, hộp dài $x$ và sâu $\frac{x^2}{100}$. Tính đến $30$ thì được $600+90=690$. Tính đến $60$ thì được $1200+720=1920$, nên phần giáo sư là $1230$.

Ông thợ làm bánh trả $20{,}70$ đồng vàng, hai chị em trả $102{,}40$ đồng, còn khoảnh của giáo sư tốn của ông $36{,}90$ đồng. Cộng lại là $160$ đồng vàng. Cắt mà không hụt chút nào, vì hàng rào chỉ là một đường thì không có diện tích.

![Hình 3. Ván và vải của ba người mua, tách rời nhau ra. Dồn lại thì thành ván và vải của cả cánh đồng.](figs/03-vi.svg)

## Con đường mòn chạy xiên

Hai chị em không muốn một mảnh có cổng, một mảnh không cổng. Họ muốn chia đất theo lối khác, bằng một con đường mòn chạy xiên qua mảnh đất. Ở mét thứ $60$, đường mòn cách con đường $40$ mét, rồi cứ đi thêm một mét thì gần lại một mét, đến mét thứ $100$ thì gặp con đường. Người chị lấy phần đất giữa con đường và đường mòn. Người em lấy phần giữa đường mòn và con sông. Ở chỗ nào thì hai chiều sâu cộng lại cũng là chiều sâu của cánh đồng.

![Hình 4. Con đường mòn chạy xiên. Ở mỗi chỗ trên con đường, chiều sâu phần người chị cộng chiều sâu phần người em là chiều sâu của cánh đồng.](figs/04-vi.svg)

"Thế thì ván của hai chị em tôi cộng lại cũng phải khớp," người chị nói. Bà Rood thử với một dải duy nhất, rộng $40$ mét.

| Một dải rộng 40 mét | Sâu ít nhất | Sâu nhiều nhất | Ván | Vải |
|---|---:|---:|---:|---:|
| người chị | 0 | 40 | 0 | 1600 |
| người em | 16 | 120 | 640 | 4800 |
| cộng cả hai | 16 | 160 | 640 | 6400 |
| mảnh đất không chia | 56 | 120 | 2240 | 4800 |

Lần này thì chẳng khớp gì cả. Đất người chị nông nhất ở đầu xa, nơi đường mòn gặp con đường. Đất người em nông nhất ở đầu gần. Ván của mỗi người dừng ở chỗ nông nhất của mình, mà đó là hai chỗ khác nhau. Nhưng ở mỗi chỗ trên đường, mỗi người đều có ít nhất là chiều sâu ít nhất của mình, nên cả hai cộng lại có ít nhất $0+16$ mét. Vì vậy mảnh đất không chia bao giờ cũng đặt được một tấm ván sâu ít nhất bằng hai tấm kia cộng lại. Cũng như thế, tấm vải của mảnh không chia không bao giờ sâu hơn hai tấm vải kia cộng lại.

![Hình 5. Chỗ nông nhất của hai phần nằm ở hai đầu ngược nhau của dải. Cộng hai chiều sâu ấy thì được ít hơn chiều sâu ít nhất của mảnh đất không chia.](figs/05-vi.svg)

Vậy thứ tự luôn là: ván của hai người, rồi ván của mảnh không chia, rồi vải của mảnh ấy, rồi vải của hai người. Mảnh không chia bị kẹp ở giữa. Mà phần còn ngờ của hai chị em thì có thể làm bé tùy ý. Mép đất của mỗi phần chỉ giảm hoặc chỉ tăng, nên với $n$ dải các mẩu thừa của mỗi phần xếp vừa một thùng rộng $\frac{40}n$ mét. Thùng của người chị cao $40$ mét, thùng của người em cao $120-16=104$ mét. Vậy phần còn ngờ bên người chị là $\frac{1600}n$, bên người em là $\frac{4160}n$, cộng lại là $\frac{5760}n$ mét vuông. Tổng hai diện tích và diện tích mảnh không chia đều nằm trong kẽ hở ấy. Vậy chúng chênh nhau ít hơn mọi độ chênh cho trước, nghĩa là chúng bằng nhau. **Diện tích hai phần cộng lại đúng bằng diện tích cả mảnh**, dù ván của hai phần cộng lại thì không khớp. Phần người chị là nửa hình vuông cạnh $40$ mét, tức $800$ mét vuông. Vậy người em được $3413\frac13-800=2613\frac13$. Cô than phiền nhiều nhất, mà phần của cô lại lớn hơn.

## Mảnh đất còn nợ

Đến lượt ông chủ cối xay đặt tờ giấy lên bàn. Giáo sư đã ký giấy ấy trước khi mua cánh đồng. Ông chủ cối xay vốn có quyền đi ngang qua cánh đồng, và ông bỏ quyền ấy để đổi lấy một lời hứa: giáo sư sẽ mua cho ông khu vườn bên kia đường. Khu vườn vẫn còn là của Sở Đường Bộ. Vườn dài $60$ mét và sâu $\frac{x(60-x)}{100}$ mét.

Vườn rộng bao nhiêu? Ta đặt cạnh nó một góc cong sâu $\frac{x^2}{100}$ mét. Ở mỗi chỗ, hai chiều sâu cộng lại là $\frac{60x}{100}$ mét, và đó là một hình tam giác dài $60$ mét, cuối cùng sâu $36$ mét. Tam giác ấy có $\frac12\cdot60\cdot36=1080$ mét vuông. Góc cong là một phần ba cái hộp của nó, tức $\frac13\cdot60\cdot36=720$. Theo quy tắc của hai chị em thì khu vườn còn lại $1080-720=360$ mét vuông.

Bà Rood có một quy tắc cho những tờ giấy như thế. Đất nằm giữa đường và sông thì tính là đất mình có. Đất nằm bên kia đường thì ở đây tính là đất mình nợ, và bà ghi chiều sâu của nó kèm dấu trừ. Vậy ở giữa khu vườn, chiều sâu không phải là $9$ mét nữa, bà ghi $-9$.

![Hình 6. Cánh đồng ở phía trên đường, khu vườn còn nợ ở phía dưới, vẽ sâu hơn thật cho dễ nhìn. Ở phía dưới đường, chỗ sâu nhất có số nhỏ nhất.](figs/06-vi.svg)

Ván và vải lúc này có chuyện lạ. Với sáu dải, ván đặt trong vườn được $260$ mét vuông, vải trùm ngoài vườn là $440$. Tính là nợ thì thành $-260$ và $-440$. Bây giờ vải lại cho số nhỏ hơn, vì ai nợ nhiều hơn thì có ít hơn.

| Khu vườn chia sáu dải | Số chặn dưới | Số chặn trên | Phần còn ngờ |
|---|---:|---:|---:|
| tính là đất có | 260 | 440 | 180 |
| tính là đất nợ | −440 | −260 | 180 |

Hai số đã đổi chỗ cho nhau, còn phần còn ngờ vẫn lớn như trước. Vậy đo một món nợ cũng được như đo một mảnh đất, và thắng cược ở bên này thì cũng thắng ở bên kia. Tích phân của khu vườn khi mang dấu trừ là $-360$. Bà Rood tính sổ sách của giáo sư vào ngày ông mua cánh đồng, khi cả ba mảnh còn là của ông và khu vườn thì ông còn nợ:

$$5333\tfrac13-360=4973\tfrac13.$$

Ông mua khu vườn của Sở Đường Bộ với giá $10{,}80$ đồng vàng, giao cho ông chủ cối xay, rồi xé tờ giấy đi.

Nhưng đừng đưa con số $4973\frac13$ cho người cắt cỏ. Người ấy phải cắt ở cả hai bên đường, mà cỏ trên đất nợ cũng dài như cỏ ở chỗ khác. Với người ấy, chiều sâu nào cũng tính không kèm dấu, và trước mặt là $5333\frac13+360=5693\frac13$ mét vuông. Có khi sổ sách ra đúng số không mà đất thì vẫn rất rộng, nếu phần nợ vừa bằng phần có.

![Hình 7. Hai câu hỏi về cùng những mảnh đất. Sổ sách thì trừ khu vườn đi, người cắt cỏ thì cộng vào.](figs/07-vi.svg)

::: {.verse}
**Cắt ra đem bán**

| Cắt ngang thì đóng cọc vào,
| ván ai nấy giữ, bên nào ra bên.
| Cắt xiên thì ván hụt liền,
| kẹp dần, đất vẫn y nguyên, vẫn bằng.
|
| Vườn kia trên giấy ghi rằng
| đất còn đang nợ, tính bằng số âm.
| Vải to, xin chớ ghi nhầm:
| mang thêm dấu ấy, số nằm thấp hơn.
:::

## Con đường đã đi

![Hình 8. Ba cách cắt và ba lý do. Tất cả dẫn đến cùng một quy tắc: diện tích cộng lại thì khớp.](figs/08-vi.svg)

Giáo sư lại ngồi trên khoảnh đất của mình. Bên kia đường, phía sau khu vườn, ông thấy một mô đất, cao ở giữa, thấp dần về hai đầu, và ông muốn có ở đó một bãi cỏ phẳng để chơi lăn bóng gỗ. Không ai được chở đất đến, cũng không ai được chở đất đi. Bãi cỏ sẽ cao bao nhiêu, và trên mô đất có chỗ nào chẳng cần đụng đến xẻng không?

## Bí mật toán học

> Cho $f$ và $g$ khả tích trên $[a;b]$, và $c$ là một số.
>
> **Cắt ngang.** Với $a<d<b$ thì $f$ khả tích trên cả hai phần, và
>
> $$\int_a^b f=\int_a^d f+\int_d^b f.$$
>
> **Cắt dọc và nhân với một số.** $f+g$ và $cf$ khả tích, và
>
> $$\int_a^b(f+g)=\int_a^b f+\int_a^b g,\qquad\int_a^b cf=c\int_a^b f.$$
>
> **Thứ tự.** Nếu $f(x)\le g(x)$ ở mọi chỗ trên $[a;b]$ thì $\int_a^b f\le\int_a^b g$.
>
> **Độ lớn.** $|f|$ khả tích, và $\left|\int_a^b f\right|\le\int_a^b|f|$.

Cách đọc các ký hiệu: $\int_a^b f$ là tích phân của $f$ từ $a$ đến $b$. $|f|$ là $f$ bỏ dấu trừ đi, tức chiều sâu của người cắt cỏ. Lý do của điều thứ hai là cái kẹp, đúng với mọi phân hoạch $P$:

$$L(f,P)+L(g,P)\le L(f+g,P)\le U(f+g,P)\le U(f,P)+U(g,P).$$

Với $c$ âm thì tổng dưới và tổng trên đổi chỗ cho nhau, như ở khu vườn. Về thứ tự: $g-f$ không bao giờ âm, nên không tấm ván nào của nó âm. Về độ lớn: trên mỗi đoạn, $|f|$ không dao động nhiều hơn $f$, nên phần còn ngờ của nó không lớn hơn. Chiều ngược lại thì sai: có khi $|f|$ khả tích mà $f$ thì không. Truyện cuối của chương này có một hàm số như thế.

Có một quy ước làm cho quy tắc thứ nhất dễ dùng hơn. Ta viết $\int_a^a f=0$ và $\int_b^a f=-\int_a^b f$: ai đi ngược con đường thì trừ đi những gì lúc trước đã cộng. Khi ấy quy tắc đúng với $a$, $b$, $d$ theo thứ tự nào cũng được. Riêng quy tắc về thứ tự thì cần $a<b$.

Từ những mảnh đã biết, bây giờ ta ghép được mảnh mới. Từ $\int_0^1x^2\,dx=\frac13$ và $\int_0^1x\,dx=\frac12$ suy ra

$$\int_0^1(3x^2-2x+5)\,dx=3\cdot\tfrac13-2\cdot\tfrac12+5=5.$$

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cắt ngang | Thêm một cọc ở nhát cắt | Cộng các mảnh |
| Cắt dọc | Hai chị em và con đường mòn chạy xiên | Tách một tổng các hàm số |
| Ván của một tổng | Hai chỗ nông nhất ở hai đầu ngược nhau | Biết là không cộng các giá trị nhỏ nhất |
| Phía dưới đường | Khu vườn còn nợ | Diện tích có dấu |
| Bỏ dấu đi | Người cắt cỏ ở cả hai bên | Hỏi về đất hay hỏi về sổ sách |

## Thử nghĩ xem

1. Tính đến mét thứ $80$, cánh đồng có $3306\frac23$ mét vuông, tính đến mét thứ $50$ thì có $1416\frac23$. Mảnh nằm giữa hai chỗ ấy có diện tích bao nhiêu?
2. Một dải đất sâu $5$ mét về phía trên đường trong $20$ mét, rồi sâu $20$ mét về phía dưới đường trong $5$ mét. Tích phân của chiều sâu là bao nhiêu, và phải cắt bao nhiêu cỏ?
3. Chiều sâu của một cánh đồng tăng gấp đôi ở mọi chỗ. Khi ấy từng tấm ván, từng tấm vải và diện tích thay đổi thế nào?

::: {.answers}
**Lời giải.** 1. $3306\frac23-1416\frac23=1890$ mét vuông. Mảnh từ cổng đến mét $50$ cộng mảnh từ mét $50$ đến mét $80$ là mảnh từ cổng đến mét $80$. 2. Tích phân là $5\cdot20-20\cdot5=0$, còn cỏ phải cắt là $200$ mét vuông. 3. Tấm ván, tấm vải nào cũng sâu gấp đôi mà rộng như cũ, nên mọi tổng tăng gấp đôi. Diện tích nằm giữa các tổng đã gấp đôi, nên cũng tăng gấp đôi.
:::

## Ghi chú lịch sử

**Hai chữ nhỏ.** Trong ký hiệu $\int_a^b$, điểm đầu và điểm cuối của con đường đứng ở chân và ở đỉnh chữ S dài. Joseph Fourier làm cho lối viết này được biết đến qua cuốn sách về nhiệt "Théorie analytique de la chaleur" năm 1822, ở trang 252. Trước đó ít lâu ông đã dùng lối viết ấy trong tập Mémoires của Viện Hàn lâm Pháp cho các năm 1819 và 1820. Trước ông, Leonhard Euler là người đầu tiên có ký hiệu cho hai đầu. Euler viết chúng trong dấu ngoặc, kèm hai từ Latinh "ab" nghĩa là "từ" và "ad" nghĩa là "đến".

*Nguồn: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics.*
