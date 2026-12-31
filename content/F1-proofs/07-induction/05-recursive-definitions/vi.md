---
title: Quy tắc tự gọi tên mình
form: 2
quote: "Bánh rán: làm bột như hôm qua, nhưng làm mới. Bột hôm qua thì xem trang hôm qua."
by: "Sổ bếp của bà cô ông giữ đèn"
---

Tờ giấy số $8$ thật láu cá. Việc phải làm thế nào thì nó không nói, chỉ bảo người đọc đi hỏi tờ khác, mà những hai lần. *Trước hết làm theo tờ số $7$. Rồi chuyển cái lớn nhất. Rồi làm theo tờ số $7$ một lần nữa.*

Việc ấy là chuyển một chồng chụp đèn. Trong nhà kho của ông giữ đèn có ba cây cọc, và ở cọc bên trái có tám cái chụp đèn bằng thủy tinh úp chồng lên nhau, cái lớn nhất nằm dưới cùng. Phải đưa tất cả sang cọc bên phải. Mỗi lần chỉ chuyển được một cái, và không được úp cái nào lên một cái nhỏ hơn, vì cái nhỏ sẽ vỡ. Về việc này, ông nội của ông giữ đèn đã viết chín tờ giấy, đánh số từ $0$ đến $8$. Mỗi tờ nói cách chuyển chừng ấy cái chụp đèn từ một cọc sang một cọc khác.

![Hình 1. Tám cái chụp đèn và ba cây cọc. Phải đưa tất cả sang cọc bên phải.](figs/01-vi.svg)

Oliver rút tờ số $7$ ra. *Trước hết làm theo tờ số $6$. Rồi chuyển cái lớn nhất. Rồi làm theo tờ số $6$ một lần nữa.* Cậu rút tờ số $6$, và tờ ấy bảo cậu xem tờ số $5$. Cậu bắt đầu thấy như có ai đang trêu mình.

Nhưng nằm dưới cùng là tờ số $0$, trên đó viết: *Không làm gì cả.*

Một quy tắc cho theo kiểu này, có chỗ bắt đầu và có cách đi từ mỗi số sang số liền sau, gọi là **định nghĩa đệ quy**. Định nghĩa ấy giải thích một thứ bằng chính thứ ấy, chỉ nhỏ hơn một cỡ. Và vì các cỡ là số tự nhiên nên xuống tám bậc thì đến $0$ và dừng lại.

## Điều tờ giấy biết

Quy tắc này có tốt không, hay chỉ láu cá thôi? Hãy xem cái chụp đèn lớn nhất. Chỉ chuyển được nó khi không có gì úp bên trên, và chỉ chuyển được sang một cọc trống. Vậy lúc đó cả bảy cái kia phải nằm ở cọc thứ ba. Đưa chúng sang đó là việc của bảy cái chụp đèn. Rồi cái lớn nhất đi, một lần. Rồi bảy cái kia phải trở lại úp lên trên, và đó lại là việc của bảy cái.

![Hình 2. Tờ số 3, chia làm ba phần. Hai cái nhỏ tránh sang một bên, cái lớn nhất đi, rồi hai cái kia trở lại úp lên trên. Ba phần tốn 3 lần, 1 lần và 3 lần chuyển.](figs/02-vi.svg)

Vậy tờ giấy đã nói hết những gì cần nói, và để phần còn lại cho tờ bên cạnh. Ai gọi đến một tờ thì nói luôn là từ cọc nào sang cọc nào. Cái lớn nhất không cản trở bảy cái kia: nó nằm dưới cùng, và cái nào úp lên nó cũng được.

Làm như vậy tốn bao nhiêu lần chuyển? Tờ số $0$ không tốn lần nào. Mỗi tờ sau tốn gấp đôi tờ trước, thêm một lần cho cái lớn nhất. Gọi $a_n$ là số lần chuyển với $n$ cái chụp đèn, ta có

$$a_0=0,\qquad a_{n+1}=2a_n+1.$$

| Số chụp đèn $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Số lần chuyển $a_n$ | $0$ | $1$ | $3$ | $7$ | $15$ | $31$ | $63$ | $127$ | $255$ |

*Bạn hãy cộng thêm một vào mỗi số ở dòng dưới, và bạn sẽ thấy một thứ quen thuộc.*

Các số ấy thành $1,2,4,8,16$ và cứ thế. Số nào cũng gấp đôi số trước, và có lý do: $a_{n+1}+1=2a_n+2=2(a_n+1)$. Số đầu tiên là $1$, nên $a_n+1=2^n$, tức là $a_n=2^n-1$. Quy tắc đi từ mỗi số sang số liền sau, và chứng minh cũng đi đúng như thế.

::: {.verse}
**Tám hỏi bảy**

| Tám rằng: "Việc ấy khó ghê,
| Hỏi anh số bảy, lành nghề hơn tôi."
| Bảy rằng: "Cứ hỏi sáu thôi."
| Tờ trên chỉ xuống, xuống rồi xuống sâu.
| Tờ nằm dưới đáy đã lâu
| Chẳng làm gì cả, việc đâu cũng thành.
:::

## Bản kê dài

Oliver không muốn bị sai đi vòng quanh nữa. Cậu muốn có *một* bản kê, mỗi lần chuyển một dòng, và cậu viết bằng bút chì lên khăn trải bàn bếp. Đến dòng $127$ thì cậu tới mép bàn. Tất cả những gì có trên khăn là chuyện bảy cái nhỏ đã tránh sang một bên. Cái lớn nhất còn chưa đi.

Cậu đếm phần còn lại: dòng $128$ cho cái lớn nhất, rồi thêm $127$ dòng nữa. "Chín tờ giấy kia cũng nói đúng ngần ấy thôi," ông giữ đèn bảo, vì ông chỉ mong lấy lại được cái khăn trải bàn.

Thêm một cái chụp đèn thì bản kê dài gấp đôi, còn xấp giấy chỉ dày thêm một tờ. Tờ nào cũng ngắn như vậy thì công việc nằm ở đâu? Nằm ở những lần gọi. Tờ số $3$ tự chuyển một cái và gọi tờ số $2$ hai lần. Mỗi lần được gọi, tờ số $2$ chuyển một cái và gọi tờ số $1$ hai lần. Vậy có $1+2+4=7$ lần chuyển. Với tờ số $8$ thì cứ thế đến $1+2+4+\dots+128=255$.

![Hình 3. Tờ số 3 với tất cả những lần gọi của nó. Số dưới mỗi tờ là số lần chuyển, tính cả các tờ giúp việc.](figs/03-vi.svg)

## Những tờ giấy chẳng ích gì

Trên những tờ như thế, muốn viết gì cũng được chăng? Alice thử vài quy tắc mà mỗi tờ cho ra một số. Cô bé hỏi: *trong bốn quy tắc này, bạn tin quy tắc nào? Hãy thử tìm tờ số $3$ theo từng quy tắc.*

| Quy tắc | Những tờ cho sẵn | Chuyện xảy ra với tờ số $3$ |
|---|---|---|
| hai lần số của tờ trước, cộng $1$ | tờ số $0$ cho $0$ | $0,1,3,7$, ổn cả |
| số của tờ trước, cộng $2$ | không có tờ nào | xuống đến tờ số $0$ thì chẳng có gì |
| cộng số của hai tờ trước | tờ số $0$ cho $0$ | tờ số $1$ hỏi tờ số $-1$, mà tờ ấy không có |
| ở tờ số $n$: lấy số mà tờ số $2n$ cho, trừ đi $n$ | tờ số $0$ cho $0$ | phải có số mà tờ số $6$ cho, rồi trừ $3$. Tờ số $6$ lại phải có số mà tờ số $12$ cho, rồi trừ $6$. Rồi đến tờ số $24$, và không bao giờ hết |

Quy tắc thứ hai không có đáy. Quy tắc thứ ba có một tờ đáy mà vẫn chưa đủ, vì quy tắc nhìn lại hai bậc nên cần hai tờ. Chuyện này giống bốn que diêm ở mục 7.3. Quy tắc cuối thì nhìn lên, mà ở phía ấy không có đáy.

Với một quy tắc tốt, mỗi tờ có đúng một giá trị. Cho hai người làm theo, mỗi người một nơi. Ở tờ số $0$ họ có cùng một số, và nếu ở một tờ nào đó họ có cùng một số thì ở tờ liền sau cũng vậy, vì họ làm cùng một việc với cùng một số. Vậy ở tờ nào họ cũng giống nhau. Đây lại là quy nạp. Còn việc tất cả các giá trị ấy gộp lại thật sự thành một dãy vô hạn thì ở đây ta tạm tin. Chương 11 sẽ dựng dãy ấy lên.

Bạn đã biết vài quy tắc như vậy rồi. Ở mục 7.2 ta viết $1+2+\dots+n$, và dấu ba chấm chỉ nói "cứ thế mà làm". Quy tắc đệ quy thì nói rõ phải làm thế nào.

| Tên | Ở dưới đáy | Từ $n$ sang $n+1$ | Những giá trị đầu |
|---|---|---|---|
| lũy thừa $2^n$ | $2^0=1$ | nhân với $2$ | $1,2,4,8,16$ |
| tổng từ $1$ đến $n$ | $0$ | cộng $n+1$ | $0,1,3,6,10$ |
| giai thừa $n!$ | $0!=1$ | nhân với $n+1$ | $1,1,2,6,24,120$ |

$n!$, đọc là "$n$ giai thừa", là tích của tất cả các số từ $1$ đến $n$. Dưới đáy của một tổng là số $0$, dưới đáy của một tích là số $1$. Bắt đầu bằng những số ấy thì chẳng làm thay đổi gì.

## Một bậc hay hai bậc

Ông giữ đèn leo cầu thang lúc thì bước một bậc, lúc thì bước hai bậc, tùy hứng. Ông có thể lên đến bậc $4$ bằng bao nhiêu cách khác nhau? Oliver tìm được năm cách: $1+1+1+1$, $2+1+1$, $1+2+1$, $1+1+2$ và $2+2$.

Với bậc $10$ thì cậu không muốn viết hết ra, và Alice nghĩ đến một tờ giấy có quy tắc. *Khi ông giữ đèn đặt chân lên bậc $10$, ông vừa ở đâu đến?* Từ bậc $9$ hoặc từ bậc $8$, không còn chỗ nào khác. Vậy số cách lên bậc $10$ bằng số cách lên bậc $9$ cộng với số cách lên bậc $8$.

![Hình 4. Bước cuối lên bậc 10. Bước ấy đi từ bậc 9 hoặc từ bậc 8.](figs/04-vi.svg)

Quy tắc này nhìn lại hai bậc nên cần hai tờ đáy. Lên bậc $0$ có một cách, là đứng yên tại chỗ, và lên bậc $1$ cũng có một cách. Rồi cứ thế: $1,1,2,3,5,8,13,21,34,55,89$. Số nào cũng là tổng của hai số trước. Đó là các số Fibonacci, và có $89$ cách lên bậc $10$.

Oliver làm theo các tờ giấy đúng từng chữ. Tờ số $10$ sai cậu đi xem tờ $9$ và tờ $8$. Tờ số $9$ sai cậu đi xem tờ $8$ và tờ $7$. Cậu đã đến tờ $8$ rồi, nhưng tờ giấy không hỏi chuyện đó, nên cậu lại chạy. Khi xong việc, cậu đã giở $177$ lượt giấy, có những tờ giở hơn ba mươi lần.

![Hình 5. Tất cả các lượt giở giấy để tìm bậc 5. Có 15 lượt, và tờ số 2 bị giở ba lần.](figs/05-vi.svg)

Còn Alice viết lên tường số $1$ và số $1$, rồi cứ viết tiếp tổng của hai số cuối. Đó là chín phép cộng. Quy tắc vẫn thế và kết quả cũng thế. Quy tắc nói con số ấy *là gì*. Đi đến con số ấy bằng đường nào cho nhanh lại là câu hỏi khác. Với bậc $30$, Oliver sẽ phải giở $2\,692\,537$ lượt, còn Alice chỉ phải cộng $29$ lần.

::: {.verse}
**Hai số trên tường**

| Bậc mười hỏi đến hai tờ,
| Tờ nào cũng phải đi nhờ hai nơi.
| Có câu hỏi quá ba mươi
| Lần rồi vẫn hỏi, đêm trôi mỏi mòn.
| Tường kia hai số con con,
| Cộng thêm chín bận là tròn việc ngay.
:::

## Con đường đã đi

![Hình 6. Cái gì dựa vào cái gì. Một quy tắc tốt cần có đáy và có đường đi xuống, rồi quy nạp mới dùng được.](figs/06-vi.svg)

Đến chiều, tám cái chụp đèn đã đứng ở cọc bên phải. Tốn $255$ lần chuyển, mỗi lần một phút, tức là bốn tiếng mười lăm phút, mà không vỡ cái nào. Ông giữ đèn nhìn chúng, vui lắm. Rồi ông sực nhớ ra là mình đã định vừa chuyển vừa lau bụi.

Oliver bỏ lên chiếu nghỉ lớn cho yên thân. Ở đó bác thợ đá đã lát những phiến đá theo hình tam giác, hàng đầu một phiến, hàng sau hai phiến, rồi hàng ba phiến. Mèo Euclid đi xuống trên những phiến đá ấy, từ phiến này sang phiến kia, mỗi lần chếch sang trái hoặc sang phải, và tối nào cũng đi một đường khác. Đến mỗi phiến đá thì có bao nhiêu đường?

## Bí mật toán học

> **Định nghĩa đệ quy.** Một dãy số $a_0,a_1,a_2,\dots$ được xác định bởi số đầu $a_0$ và một quy tắc cho $a_{n+1}$ từ $n$ và $a_n$. Có nhiều nhất một dãy như thế. Nếu quy tắc nhìn lại $r$ chỗ thì cần $r$ số đầu.
>
> **Tổng và tích.** Với các số $a_1,a_2,a_3,\dots$
> $$\begin{gathered}\sum_{i=1}^{0}a_i=0,\qquad \sum_{i=1}^{n+1}a_i=\Bigl(\sum_{i=1}^{n}a_i\Bigr)+a_{n+1},\\ \prod_{i=1}^{0}a_i=1,\qquad \prod_{i=1}^{n+1}a_i=\Bigl(\prod_{i=1}^{n}a_i\Bigr)\cdot a_{n+1}.\end{gathered}$$
>
> **Giai thừa.** $0!=1$ và $(n+1)!=(n+1)\cdot n!$.
>
> **Các số Fibonacci.** $F_0=0$, $F_1=1$ và $F_{n+2}=F_{n+1}+F_n$.

$\sum_{i=1}^{n}a_i$ đọc là "tổng các $a_i$ với $i$ từ $1$ đến $n$". Chữ $i$ chỉ dùng để đếm, thay bằng chữ khác cũng được. Chẳng hạn $\sum_{i=1}^{4}i^2=1+4+9+16=30$. Trong $\sum_{i=1}^{0}a_i$ thì không có số nào từ $1$ đến $0$, nên không có gì để cộng, và tổng bằng $0$. Dấu $\prod$ làm việc tương tự cho một tích. Dãy Fibonacci quen dùng bắt đầu sớm hơn dãy của ta một chỗ, bằng số $0$. Vậy số cách lên bậc $n$ là $F_{n+1}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc tự gọi tên mình | Tờ số $8$ bảo ta xem tờ số $7$ | Gói một việc dài vào một câu ngắn |
| Cái đáy | Tờ số $0$: không làm gì cả | Không có đáy thì quy tắc chẳng nói gì |
| Gấp đôi và thêm một | Bảy cái tránh đi, cái lớn nhất, bảy cái trở lại | $2^n-1$ lần chuyển |
| Nhìn xuống, và nhìn đủ xa | Bốn quy tắc trên các tờ giấy | Phân biệt quy tắc tốt với quy tắc hỏng |
| Bước cuối | Từ bậc $9$ hoặc từ bậc $8$ | Tìm ra quy tắc bằng cách hỏi việc cuối cùng là gì |
| Giữ lại kết quả | Hai số trên tường | Vẫn quy tắc ấy mà ít việc hơn |

## Thử nghĩ xem

1. Một dãy bắt đầu bằng $a_0=2$, và $a_{n+1}=3a_n-2$. Hãy tính đến $a_4$. Đoán một công thức rồi chứng minh.
2. Vì sao $0!=1$ chứ không phải $0$? Hãy xem khi ấy $1!$ sẽ thành gì.
3. Bây giờ ông giữ đèn bước cả ba bậc một lần. Quy tắc nào cho số cách lên bậc $n$, cần bao nhiêu tờ đáy, và có bao nhiêu cách lên bậc $5$?

::: {.answers}
**Lời giải.** 1. $2,4,10,28,82$. Các số này lớn hơn $1,3,9,27,81$ một đơn vị, nên ta đoán $a_n=3^n+1$. Số đầu khớp, $3^0+1=2$. Bước quy nạp: nếu $a_n=3^n+1$ thì $3a_n-2=3^{n+1}+3-2=3^{n+1}+1$. 2. $1!$ là $1\cdot0!$. Nếu $0!=0$ thì mọi giai thừa đều bằng $0$. Tích không có thừa số nào phải là số mà nhân vào thì không thay đổi gì, tức là $1$. 3. Bước cuối cùng đến từ dưới một, hai hoặc ba bậc, nên ta cộng ba số trước đó. Cần ba tờ đáy, cho $0$, $1$ và $2$: $1$, $1$, $2$. Rồi đến $4$, $7$ và $13$, vậy có $13$ cách lên bậc $5$.
:::

## Ghi chú lịch sử

**Quý ông người Xiêm.** Năm 1883 ở Paris ra đời một trò chơi có những chiếc đĩa trên ba cây cọc. Tác giả ghi trên đó là một ông N. Claus nào đó ở Xiêm, thuộc trường Li-Sou-Stian. Đảo thứ tự các chữ cái của Claus thì được Lucas, và người đứng sau trò chơi chính là nhà toán học Pháp Édouard Lucas. Đi kèm trò chơi là một câu chuyện: trong một ngôi đền, các tu sĩ chuyển $64$ chiếc đĩa vàng theo cũng những luật ấy. Họ cần ít nhất $2^{64}-1$ lần chuyển. Đó vẫn là quy tắc của những cái chụp đèn, sâu $64$ tầng. Ở tầng nào cũng vậy, mỗi tờ gọi tờ bên dưới hai lần, nên số lần chuyển mới lớn đến thế.

*Nguồn: "The Towers of Hanoi", MacTutor History of Mathematics Archive.*

**Bầy thỏ sau bức tường.** Năm 1202, Leonardo ở Pisa, người ta gọi là Fibonacci, đưa một câu hỏi vào cuốn sách tính toán *Liber abaci* của mình. Một người thả một cặp thỏ vào một nơi có tường vây bốn phía. Mỗi cặp thỏ, từ tháng tuổi thứ hai, tháng nào cũng sinh thêm một cặp. Sau một năm có bao nhiêu cặp? Tháng nào ta cũng có những cặp của tháng trước, cộng thêm số cặp con, đúng bằng số cặp của hai tháng trước. Đó chính là quy tắc của cầu thang nhà ông giữ đèn. Dãy trong sách của ông bắt đầu bằng $1,2,3,5$, và sau mười hai tháng thì có $377$ cặp.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Leonardo Pisano Fibonacci", MacTutor History of Mathematics Archive.*
