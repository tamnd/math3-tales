---
title: Khi hai con thằn lằn gặp nhau
form: 2
quote: "Sáng tôi còn đỏ, trưa đã xanh, và đến giờ uống trà thì tôi thôi không mua khăn quàng nữa."
by: "Một con thằn lằn ở góc ấm của chiếc hộp"
---

Hai con thằn lằn gặp nhau trên một hòn đá hẹp thì thật khó xử, nhất là khi cả hai đều lịch sự. Giả sử một con đỏ và một con vàng. Chẳng con nào muốn giữ riêng cho mình một màu mà con kia không có. Thế là chúng cúi chào, và khi ngẩng lên thì cả hai đã thành xanh lam. Chúng sống trong một chiếc hộp kính lớn lót cát ấm. Chủ chiếc hộp là người giữ cốc, ông bày ấm chén quanh đó, vì lũ thằn lằn thích hơi nóng của siêu nước còn ông thì thích có bạn. Bên cạnh, từ mùa xuân đến giờ, có một họa sĩ ngồi trên chiếc ghế gấp. Người ta đã hẹn cho ông vẽ cả gia đình thằn lằn lên nắp hộp bánh quy, nhưng ông chỉ còn đúng một tuýp màu. "Tôi sẽ bắt đầu," ông bảo Alice và Oliver, hai người khách nhỏ hay sang xem, "vào ngày tất cả chúng nó cùng một màu."

Sáng hôm ấy có $13$ con đỏ, $15$ con vàng và $17$ con xanh lam. Liệu có ngày nào ông được mở tuýp màu không?

## Luật lịch sự

Nếu hai con khác màu gặp nhau, cả hai cùng đổi sang màu thứ ba. Nếu hai con cùng màu gặp nhau, chúng gật đầu, và không có gì xảy ra. Những con khác giữ nguyên màu, không con nào bỏ đi, nên tổng $13+15+17=45$ luôn như cũ. Có cách nào xếp thứ tự các cuộc gặp để cuối cùng cả $45$ con cùng một màu không?

![Hình 1. Chiếc hộp buổi sáng: 13 con đỏ, 15 con vàng và 17 con xanh lam.](figs/01-vi.svg)

![Hình 2. Một cuộc gặp làm gì. Hai con khác màu gặp nhau và cùng đổi sang màu thứ ba. Các số bên dưới, theo thứ tự đỏ, vàng, xanh lam, cho biết 13, 15 và 17 trở thành bao nhiêu.](figs/02-vi.svg)

Bạn có thể chơi bằng ba loại cúc áo hoặc ba loại hạt đậu, và lúc đầu nên lấy ít hơn bốn mươi lăm chiếc. Nhưng hãy nhớ rằng câu hỏi là về chiếc hộp có $13$, $15$ và $17$ con. Hãy thử trên giấy: chỉ cần ba con số, và ở mỗi cuộc gặp hai số giảm $1$, số thứ ba tăng $2$.

Oliver có một kế hoạch, và đó là một kế hoạch tốt. Nếu có lúc nào số con đỏ bằng số con vàng, thì cho hai màu ấy gặp nhau, mỗi lần một đỏ một vàng, cho đến khi cả hai màu đều hết. Khi ấy tất cả đều xanh lam. Vậy cậu chỉ cần làm cho hai trong ba số bằng nhau. Đây là những gì cậu ghi lại.

| Hai con nào gặp nhau | Đỏ | Vàng | Xanh lam | Vàng trừ đỏ | Xanh lam trừ vàng | Xanh lam trừ đỏ |
|---|---:|---:|---:|---:|---:|---:|
| lúc đầu | $13$ | $15$ | $17$ | $2$ | $2$ | $4$ |
| đỏ và xanh lam | $12$ | $17$ | $16$ | $5$ | $-1$ | $4$ |
| vàng và xanh lam | $14$ | $16$ | $15$ | $2$ | $-1$ | $1$ |
| đỏ và vàng | $13$ | $15$ | $17$ | $2$ | $2$ | $4$ |

Hai lần chỉ còn thiếu có $1$. "Có một thôi mà!" họa sĩ thì thầm, tay đã cầm sẵn cái nắp tuýp màu. Nhưng sau cuộc gặp thứ ba, mọi thứ lại y như lúc sáng, và ông vặn nắp vào.

## Chẵn và lẻ không có ý kiến

Alice thử trước hết một câu hỏi hay giúp được trong những trò chơi như thế: số nào chẵn, số nào lẻ. Lúc đầu cả ba số đều lẻ. Trong bức tranh mà họa sĩ mong, ba số là $45$, $0$ và $0$, tức là một số lẻ và hai số chẵn. Rồi cô cho một con vàng gặp một con xanh lam, và cả hai thành đỏ. Bây giờ có $15$ con đỏ, $14$ con vàng và $16$ con xanh lam: một số lẻ và hai số chẵn. Bức tranh mà họa sĩ mong cũng đúng như vậy.

Vậy chẵn và lẻ không phản đối gì. Điều đó chưa có nghĩa là làm được. Điều đó chỉ có nghĩa là câu hỏi này còn quá thô. Alice nhìn lại các hiệu trong bảng của Oliver: $2;5;2;2$. Rồi $2;-1;-1;2$. Rồi $4;4;1;4$. Mỗi hiệu hoặc giữ nguyên, hoặc nhảy đúng $3$. Vậy số cần hỏi ở đây là *ba*.

## Ba chiếc ghế xếp vòng tròn

Hãy chia mỗi số cho $3$ và chỉ nhìn phần còn lại, tức là **số dư**. Với $13$, số dư là $1$, với $15$ là $0$, với $17$ là $2$. Hãy hình dung ba chiếc ghế xếp vòng tròn, mang các số $0$, $1$ và $2$. Mỗi màu ngồi vào chiếc ghế mang số dư của mình. Đỏ ngồi ghế $1$, vàng ngồi ghế $0$, xanh lam ngồi ghế $2$. Ba màu, ba chiếc ghế khác nhau.

Một cuộc gặp làm gì? Màu nào mất một con thì lùi một ghế. Màu được thêm hai con thì tiến hai ghế. Nhưng trong một vòng ba chiếc ghế, tiến hai cũng là lùi một!

![Hình 3. Một cuộc gặp giữa đỏ và xanh lam. Đỏ và xanh lam lùi một ghế, vàng tiến hai ghế, và cả ba đã dời chỗ giống hệt nhau.](figs/03-vi.svg)

Vậy con nào gặp con nào cũng thế cả. Đây là ba loại cuộc gặp, cùng các số dư mà mỗi loại tạo ra từ $1;0;2$.

| Hai con nào gặp nhau | Đỏ, vàng, xanh lam thay đổi | Số dư trước | Số dư sau |
|---|---|---|---|
| đỏ và vàng | $-1$; $-1$; $+2$ | $1;0;2$ | $0;2;1$ |
| đỏ và xanh lam | $-1$; $+2$; $-1$ | $1;0;2$ | $0;2;1$ |
| vàng và xanh lam | $+2$; $-1$; $-1$ | $1;0;2$ | $0;2;1$ |

Ở mỗi cuộc gặp, cả ba màu cùng nhau lùi một ghế. Trước đó ba màu ngồi ba ghế khác nhau, nên sau đó vẫn là ba ghế khác nhau.

![Hình 4. Các ghế lúc đầu và sau những cuộc gặp tiếp theo. Đ, V và X là đỏ, vàng và xanh lam. Sau ba cuộc gặp, mỗi màu trở về chiếc ghế đầu tiên của mình.](figs/04-vi.svg)

Còn bức tranh của họa sĩ? Ở đó một màu có $45$ con và hai màu kia có $0$ con. Cả ba số đều chia hết cho $3$, nên cả ba màu phải cùng ngồi trên ghế $0$. Từ ba chiếc ghế khác nhau, chúng không bao giờ về được một ghế. Bốn mươi lăm con thằn lằn sẽ không bao giờ cùng màu, và họa sĩ có thể gấp ghế lại.

![Hình 5. Điều họa sĩ cần và điều ông nhận được. Bên trái, cả ba màu ngồi trên ghế 0. Bên phải, ba màu ngồi trên ba chiếc ghế khác nhau.](figs/05-vi.svg)

Một điều mà không nước đi hợp lệ nào làm thay đổi được gọi là một **bất biến**. Ở đây, chính các ghế thì thay đổi sau mỗi cuộc gặp. Bất biến là: đó luôn là ba chiếc ghế khác nhau.

::: {.verse}
**Những con thằn lằn lịch sự**

| Vàng cùng đỏ gặp hôm qua,
| Cúi chào, đổi áo, thế là thành xanh.
| Ba màu ba ghế vòng quanh,
| Mỗi lần gặp gỡ, ba anh cùng dời.
| Chẳng ai nán lại nghỉ ngơi,
| Nên ba chỗ khác muôn đời khác nhau.
| Đích là một ghế, ba màu,
| Ba anh ba chỗ, tìm đâu ra đường.
:::

## Thêm một con thằn lằn

Alice còn đang viết dòng cuối thì có gì đó động đậy trong cát. Một quả trứng vừa nở, và một con thằn lằn đỏ bé xíu chui ra, gật đầu chào mọi người. Bây giờ có $14$ con đỏ, $15$ con vàng và $17$ con xanh lam.

Các số dư là $2$, $0$ và $2$. Đỏ và xanh lam ngồi chung một ghế, và sẽ ngồi chung mãi mãi. Vậy số dư không phản đối một chiếc hộp toàn màu vàng. Nhưng như thế ta đã biết là làm được chưa? Chưa. Phải có người chỉ ra các cuộc gặp. Một con vàng gặp một con xanh lam, thế là có $16$ con đỏ, $14$ con vàng và $16$ con xanh lam. Bây giờ số con đỏ bằng số con xanh lam. Chúng gặp nhau từng đôi, mười sáu lần, và cả gia đình thành màu vàng.

![Hình 6. Thêm một con đỏ: 14, 15, 17, rồi 16, 14, 16, và sau mười sáu cuộc gặp nữa là 0, 46, 0.](figs/06-vi.svg)

Trong một chiếc hộp nhỏ có $4$ con đỏ, $5$ con vàng và $7$ con xanh lam, mọi chuyện cũng vậy. Các số dư là $1$, $2$ và $1$, và chúng không ngăn cả hộp thành màu vàng. Vàng gặp xanh lam, được $6;4;6$, rồi sau sáu cuộc gặp nữa là $0;16;0$. Tất cả là bảy cuộc gặp. Bạn hãy lấy mười sáu chiếc cúc áo và làm thử.

Cứ khi hai số dư bằng nhau thì lúc nào cũng làm được ư? Có người đã xét hết mọi chiếc hộp có nhiều nhất $30$ con thằn lằn với ít nhất hai màu. Trong chiếc hộp nào cũng vậy, một màu có thể thắng, nghĩa là cả hộp thành màu ấy, đúng khi hai màu kia có cùng số dư. Với những chiếc hộp lớn hơn, đó chưa phải là chứng minh, nhưng là lý do tốt để đi tìm một chứng minh.

## Nên hỏi số nào?

Với những chiếc cốc được lật mỗi lần hai chiếc, ta hỏi chẵn hay lẻ, còn với thằn lằn, ta hỏi số ba. Làm sao biết được? Hãy viết ra mọi thay đổi mà một nước đi có thể gây ra cho một con số. Với những chiếc cốc, đó là $+2$, $0$ hoặc $-2$. Cả ba đều chia hết cho $2$, nên số dư khi chia cho $2$ giữ nguyên mãi mãi.

Với thằn lằn, đó là $-1$ hoặc $+2$, và chỉ có $1$ là ước của cả hai. Nhưng hai thay đổi ấy cách nhau $3$, nên trên vòng ba chiếc ghế chúng là cùng một bước. Số dư của mỗi màu có đổi, nhưng cả ba màu đổi cùng nhau. Vậy khi có nhiều con số, chỉ cần số chia là ước của mọi *khoảng cách* giữa các thay đổi.

| Nước đi | Một con số thay đổi | Chia cho | Vì sao |
|---|---|---:|---|
| lật hai chiếc cốc | $+2$, $0$ hoặc $-2$ | $2$ | là ước của mọi thay đổi |
| hai con thằn lằn gặp nhau | $-1$ hoặc $+2$ | $3$ | là ước của khoảng cách |
| xé một mảnh giấy làm bốn | $+3$ | $3$ | là ước của thay đổi duy nhất |
| lấy bốn hoặc năm chiếc kẹo trong túi | $-4$ hoặc $-5$ | chỉ $1$ | khoảng cách là $1$ |

Ở hàng cuối, các số dư im lặng, và ta cần một ý tưởng khác.

Hàng thứ ba có thể thử ngay. Bạn lấy một tờ giấy và xé làm bốn mảnh. Lấy một mảnh bất kỳ, lại xé làm bốn, và cứ thế. Có lúc nào được đúng $100$ mảnh không? Còn $50$ mảnh? Mỗi lần xé, một mảnh mất đi và bốn mảnh xuất hiện. Lúc đầu là $1$, nên số dư khi chia cho $3$ mãi mãi là $1$. Số $50=3\cdot16+2$ có số dư $2$, nên $50$ không bao giờ xuất hiện. Nhưng $100=1+3\cdot33$, và sau $33$ lần xé, bạn có đủ trăm mảnh, kèm theo một sàn nhà cần quét.

![Hình 7. Giấy bị xé. Có 1, 4, 7, 10 mảnh, và mỗi số ấy nằm trên hàng có số dư 1.](figs/07-vi.svg)

## Con đường đã đi

Họa sĩ nhìn lại thì thấy tuýp của mình là màu vàng. Ông cúi chào con thằn lằn bé nhất, nhờ nó chui ra muộn hơn bữa sáng mà bức tranh mới vẽ được. Con thằn lằn không biết làm gì, và cũng cúi chào.

![Hình 8. Từ chẵn lẻ đến ba chiếc ghế, và từ một chữ "không bao giờ" đến một bức tranh.](figs/08-vi.svg)

::: {.verse}
**Hỏi ai bây giờ**

| Hỏi hai, hai chỉ ngồi im,
| Hỏi ba mới thấy điều tìm bấy lâu.
| Chọn ai, hãy ngắm từ đầu:
| Hai nơi bớt một, nơi sau thêm đôi.
| Hai bên cách mấy, đo rồi:
| Đúng ba bậc thước, hết hồi đoán mò.
| Số ba ta gọi chuyện trò,
| Những con số khác, khỏi lo hỏi nhầm.
:::

Rồi người giữ cốc mang hóa đơn tiền trà ra, và có tới bốn tờ: $1$ đồng, nửa đồng, một phần ba đồng và một phần tư đồng. Chiếc máy tính tiền cũ của ông mỗi lần chỉ gộp được hai tờ. Máy cộng hai tờ lại, và vì là một chiếc máy tham lam, máy cộng thêm cả tích của chúng. Alice và Oliver được tự chọn thứ tự. Thứ tự nào rẻ nhất?

## Bí mật toán học

> **Nếu mọi thay đổi mà một nước đi tạo ra đều để lại cùng một số dư khi chia cho $m$, thì mọi số đếm cùng nhau đi qua các số dư, và hiệu của hai số đếm giữ số dư của mình mãi mãi.**

Hai số có cùng số dư khi chia cho $3$ được gọi là đồng dư theo môđun $3$, và ta viết $a\equiv b\pmod 3$. Với thằn lằn, cả bí mật nằm trong một hàng:

$$
-1\equiv2\pmod 3
$$

Số dư của $-1$ là $2$, vì $-1=3\cdot(-1)+2$. Trên vòng ghế, lùi một bước từ ghế $0$ thì đến đúng ghế $2$.

Gọi $d$, $v$ và $x$ là số con đỏ, số con vàng và số con xanh lam. Sau mỗi cuộc gặp

$$
\begin{gathered}
d_{\text{mới}}\equiv d-1,\quad v_{\text{mới}}\equiv v-1,\\
x_{\text{mới}}\equiv x-1\pmod 3
\end{gathered}
$$

Ta đọc như sau: nếu chỉ nhìn số dư thì mỗi số trong ba số đều giảm $1$. Vì vậy $v-d$ giữ nguyên số dư, và $x-v$ cùng $x-d$ cũng thế. Nếu cuối cùng mọi con đều đỏ thì $v=x=0$, nên $x-v$ phải có số dư $0$ ngay từ đầu. Với $15$ và $17$, số dư ấy là $2$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số dư | Những chiếc ghế xếp vòng tròn | Bỏ đi mọi thứ không quan trọng |
| Tiến hai là lùi một | Ba chiếc ghế, và ai cũng đi cùng một hướng | Thấy rằng mọi loại nước đi làm cùng một việc |
| Ba chiếc ghế khác nhau | Họa sĩ với một tuýp màu | Chỉ ra rằng $13$, $15$, $17$ không bao giờ về một màu |
| Số chia phù hợp | Hai kiểu bước, cách nhau ba bậc | Chọn số chia: ước của mọi thay đổi, hoặc ít nhất là của mọi khoảng cách giữa hai thay đổi |
| Không bị cấm chưa phải là có đường | Mười sáu cuộc gặp sau quả trứng | Nhớ rằng phải có người chỉ ra các nước đi |

## Thử nghĩ xem

1. Trong hộp có $6$ con đỏ, $8$ con vàng và $10$ con xanh lam. Có thể đưa tất cả về một màu không? Còn $2$, $5$ và $8$ thì những màu nào thắng được?
2. Một băng giấy được xé làm $6$ mảnh, rồi một trong các mảnh lại được xé làm $6$, và cứ thế. Số mảnh có thể là những số nào? Có lúc nào được $101$ mảnh không? Được $100$ mảnh không?
3. Một con ếch ngồi ở số $0$ trên một trục số dài. Mỗi lần nó nhảy $4$ sang phải hoặc $6$ sang trái, bao nhiêu lần cũng được. Nó có đến được số $7$ không? Có đến được số $2$ không?

::: {.answers}
**Lời giải.**

1. Với $6;8;10$, các số dư là $0;2;1$. Ba số dư khác nhau, nên không bao giờ được. Với $2;5;8$, cả ba số dư đều là $2$, và màu nào cũng thắng được. Đỏ: một con đỏ gặp một con xanh lam, được $1;7;7$, rồi vàng gặp xanh lam bảy lần. Vàng: vàng gặp xanh lam hai lần, được $6;3;6$, rồi đỏ gặp xanh lam sáu lần. Xanh lam: vàng gặp xanh lam một lần, được $4;4;7$, rồi đỏ gặp vàng bốn lần.
2. Mỗi lần xé thêm năm mảnh, nên số dư khi chia cho $5$ luôn là $1$. Số $101=1+5\cdot20$ xuất hiện sau $20$ lần xé. Số $100$ có số dư $0$ nên không bao giờ xuất hiện.
3. Cả hai bước nhảy đều là số chẵn, nên ếch chỉ ở trên các số chẵn và không bao giờ đến $7$. Nó đến được $2$: hai bước sang phải và một bước sang trái cho $8-6=2$.
:::

## Ghi chú lịch sử

**Trò chơi trên năm góc.** Bài thứ hai của kỳ thi Olympic Toán Hoa Kỳ năm 2011 là một trò chơi một người. Ở mỗi góc của một ngũ giác có một số nguyên, và tổng là $2011$. Mỗi lượt, người chơi bớt cùng một số nguyên $m$ ở hai góc kề nhau và thêm $2m$ vào góc đối diện. Thắng ở một góc nghĩa là cả $2011$ nằm ở góc ấy còn các góc khác là $0$. Đề bài yêu cầu chứng minh rằng với mỗi cách bắt đầu có đúng một góc thắng được. Bản lời giải nhìn vào số dư khi chia cho $5$: đánh số các góc từ $0$ đến $4$, nhân mỗi số với số của góc rồi cộng lại, và số dư của tổng này không đổi. Đó lại là vòng ghế của chúng ta, lần này có năm chiếc.

*Nguồn: Olympic Toán Hoa Kỳ 2011, Bài 2, cùng bản lời giải của Evan Chen, web.evanchen.cc.*
