---
title: Tháp đất sét mảnh
form: 2
quote: "Ai bảo tôi làm mất một kí đất thì làm ơn nhìn xuống gầm bàn trước đã."
by: "Oliver, bên chiếc cân"
---

Gói cuối cùng của người đưa thư nằm trên bàn cân. Đó là một cục đất sét xám, sờ vào mát tay, bên cạnh có mảnh giấy: *Mỗi ngày hãy cân tôi, rồi cân cả bản vẽ.* Cân chỉ 1 kilôgam.

Bác Vessolm có một tấm ván dài một mét, trên đó bác đắp những bức tường dày 5 xentimét. Với loại tường này bác thuộc lòng một điều: cứ 100 xentimét vuông, nhìn từ mặt bên, thì nặng một kilôgam. Vậy chỉ cần xem đường viền là biết cân nặng. Đó là diện tích dưới đường cong, mà diện tích dưới đường cong là tích phân (Chương 10). Nếu vị trí $x$ tính bằng mét, độ cao tính bằng xentimét, thì tích phân của độ cao từ 0 đến 1 chính là cân nặng tính bằng kilôgam.

Ngày 1, cục đất thành một mái lều thấp, rộng 100 xentimét, ở giữa cao 2 xentimét. Tối nào cậu Oliver cũng dồn đất lại rồi đắp một mái lều mới. Ngày $n$, chân lều trải từ mép trái đến chỗ $\frac1n$ mét, và lều cao $2n$ xentimét. Không thêm chút đất nào, cũng không rơi mất chút nào.

| Ngày | Rộng (cm) | Cao (cm) | Cân nặng (kg) | Độ cao tại chỗ 0,3 (cm) |
|---:|---:|---:|---:|---:|
| 1 | 100 | 2 | 1 | 1,2 |
| 2 | 50 | 4 | 1 | 3,2 |
| 3 | 33,3 | 6 | 1 | 1,2 |
| 4 | 25 | 8 | 1 | 0 |
| 10 | 10 | 20 | 1 | 0 |
| 50 | 2 | 100 | 1 | 0 |

![Hình 1. Cùng một kilôgam đất sét trong ngày 1, 2, 5 và 10. Mái lều hẹp dần và cao dần.](figs/01-vi.svg)

## Đem bản vẽ lên cân

"Một kí, một kí, một kí," cô bé Alice đọc danh sách của mình. "Giới hạn của dãy này là một kí. Vậy bản vẽ của cái tháp hoàn thành cũng nặng một kí."

Muốn kiểm tra thì phải có bản vẽ. Bản vẽ được làm từng chỗ một: ở mỗi chỗ, xem độ cao ổn định về số nào. Tại chỗ 0,3, đất kéo đến, cao lên, rồi từ ngày 4 thì đi mất. Chỗ $x>0$ nào khác cũng có một ngày như thế, vì đến lúc nào đó $\frac1n$ sẽ nhỏ hơn $x$. Còn ở mép trái, $x=0$, ngày nào lều cũng cao 0. Vậy trong bản vẽ, *mọi* chỗ đều cao 0. Đó là một tấm ván trống, chẳng nặng chút nào.

![Hình 2. Chỗ 0,3 thấy gì từng ngày, và chiếc cân thấy gì.](figs/02-vi.svg)

Gọi $g_n$ là độ cao ngày $n$, hai kết quả viết ra như sau:

$$\begin{gathered}\lim_{n\to\infty}\int_0^1 g_n(x)\,dx=1,\\ \int_0^1\Big(\lim_{n\to\infty}g_n(x)\Big)dx=0.\end{gathered}$$

Cân trước rồi lấy giới hạn, hay lấy giới hạn trước rồi cân: **không được đổi chỗ giới hạn và tích phân** khi chưa có lý do. Chẳng có chút đất nào biến mất, vì ngày nào cả cục đất cũng nằm trên ván. Nhưng bản vẽ chỉ hỏi từng chỗ riêng lẻ. Chỗ nào rồi cũng có ngày cái tháp bỏ đi. Nhưng chẳng ngày nào cái tháp bỏ đi khỏi *mọi* chỗ cùng một lúc.

::: {.verse}
**Cái tháp**

| Vẫn nguyên một kí, rõ ràng,
| Mỗi ngày một hẹp, lại càng thêm cao.
| Hỏi từng chỗ một xem sao,
| Chỗ nào cũng đáp: "Tháp nào ở đây?
| Tháp qua từ mấy hôm nay."
| Riêng cân vẫn nói mỗi ngày một câu.
:::

## Tấm chăn trùm lên ván

Muốn không mất cân, ta cần một ngày dùng chung cho mọi chỗ, gọi tắt là ngày chung. Khe hở cho phép hẹp đến đâu cũng phải có một ngày mà từ đó trở đi, khe hở giữa mô hình và bản vẽ ở khắp nơi đều hẹp hơn mức ấy. Đó là hội tụ đều (Truyện 14.2). Cái tháp không có ngày chung, khe hở lớn nhất của tháp còn lên tới $2n$.

Giả sử một ngày nào đó khe hở lớn nhất là $M$ xentimét. Khi ấy toàn bộ phần chênh giữa mô hình và bản vẽ nằm trong một dải quanh bản vẽ, lên trên nhiều nhất $M$, xuống dưới nhiều nhất $M$. Hãy trải một tấm chăn dày $M$ suốt chiều dài tấm ván. Cân nặng chênh nhau không thể quá cân nặng của tấm chăn. Với tấm ván từ $a$ đến $b$, điều đó là

$$\Big|\int_a^b f_n(x)\,dx-\int_a^b f(x)\,dx\Big|\le M\cdot(b-a).$$

Nếu $M$ tiến về 0 mà chiều dài giữ nguyên thì tấm chăn nhẹ đi bao nhiêu cũng được, và cân nặng của các mô hình tiến về cân nặng của bản vẽ. Bản vẽ chắc chắn có cân nặng: các mô hình không có bước nhảy thì bản vẽ cũng không (Truyện 14.3), nên có tích phân (Chương 10). Với những mô hình có bước nhảy, định lý vẫn đúng, miễn là mỗi mô hình có tích phân. Điều này ở đây ta tạm tin, không chứng minh.

![Hình 3. Phần chênh giữa mô hình và bản vẽ nằm gọn dưới một tấm chăn dày bằng khe hở lớn nhất.](figs/03-vi.svg)

Tấm chăn không chỉ để cân đất sét. Không dụng cụ nào của Chương 12 cho ta công thức diện tích dưới đường hình chuông $e^{-x^2}$ từ 0 đến 0,5. Nhưng đa thức $1-x^2+\frac{x^4}2$ ở rất gần đường ấy, vì số hạng tiếp theo là $\frac{x^6}6$ và sai lệch không lớn hơn số hạng ấy (Chương 9). Trên khúc này, số hạng ấy nhiều nhất là $\frac{0{,}5^6}6$, khoảng 0,0026. Diện tích dưới đa thức là $\frac12-\frac1{24}+\frac1{320}$, khoảng 0,4615. Tấm chăn dài nửa đơn vị. Vậy diện tích dưới hình chuông chỉ chênh với số này nhiều nhất 0,0013.

## Hai điều phải dè chừng

Thứ nhất, có ngày chung là đủ, nhưng không phải lúc nào cũng cần. Tấm ván đã nạo, ngày $n$ có độ cao $x^n$, thì không có ngày chung. Ở tấm ván ấy độ cao tính bằng mét, mà một mét là 100 xentimét, nên mô hình ngày $n$ nặng $\frac{100}{n+1}$ kilôgam. Số này tiến về 0, và bản vẽ cũng nặng 0. Những chỗ còn cách xa bản vẽ đều dồn vào một khúc hẹp ở cuối ván. Chúng chẳng nặng bao nhiêu, vì không chỗ nào cao quá một mét.

Thứ hai, chiều dài phải giữ nguyên. Bác Vessolm lấy cây cán bột, cán chính cục đất ấy ra như cán bánh trên chiếc bàn dài nhất trong sân. Ngày $n$, tấm bánh dài $n$ mét và dày $\frac1n$ xentimét. Ta coi như chiếc bàn dài mãi không hết.

| Ngày | Dài (m) | Dày (cm) | Khe hở lớn nhất so với bàn trống | Cân nặng (kg) |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 |
| 10 | 10 | 0,1 | 0,1 | 1 |
| 100 | 100 | 0,01 | 0,01 | 1 |

Ở đây có ngày chung cho mọi độ rộng, thế mà ngày nào cũng một kilôgam, còn bản vẽ là một cái bàn trống. Tấm bánh mỏng đi bao nhiêu lần thì lại dài ra bấy nhiêu lần, và tấm chăn cũng vậy.

![Hình 4. Cái tháp vươn lên cao, tấm bánh chạy sang phải. Cả hai giữ nguyên một kilôgam, và cả hai bản vẽ đều trống.](figs/04-vi.svg)

## Vết giũa

Còn độ dốc thì sao? Bác Vessolm lấy giũa mài một tấm ván phẳng. Giũa để lại những gợn sóng nhỏ. Mỗi ngày bác dùng một cây giũa mịn hơn, và độ cao ngày $n$ là

$$f_n(x)=\frac{\sin(nx)}{n},$$

lần này cả vị trí lẫn độ cao đều tính bằng xentimét. Sin không bao giờ quá 1, nên sóng cao nhiều nhất $\frac1n$. Có ngày chung, và bản vẽ phẳng, độ dốc ở đâu cũng bằng 0. Bây giờ tính độ dốc của mô hình. Độ dốc của sin là cosin, còn số $n$ ở bên trong thì ra ngoài thành thừa số (Chương 7). Thừa số ấy triệt tiêu với $n$ ở mẫu, nên độ dốc là $\cos(nx)$. Tại $x=0$, ngày nào số này cũng bằng 1. Sóng thấp dần nhưng cũng ngắn dần, nên vẫn dốc y như cũ. Nhìn qua một chiếc kính phóng to cả chiều dài lẫn chiều cao 1000 lần, tấm ván ngày 1000 giống hệt tấm ván ngày 1.

![Hình 5. Vết giũa trong ngày 1, ngày 4 và ngày 16. Sóng thấp dần, và tại 0 đường nào cũng xuất phát với độ dốc 1.](figs/05-vi.svg)

Vậy độ cao có ngày chung thì vẫn chưa nói gì được về độ dốc. Muốn có độ dốc, phải đòi một lời hứa cho chính các độ dốc. Giả sử *độ dốc* của các mô hình có ngày chung và không có bước nhảy, và tại một chỗ $c$ các độ cao ổn định. Khi ấy bản vẽ có độ dốc, và đó là giới hạn của các độ dốc.

Lý do lại là tấm chăn, cùng với hai cuốn sổ của Chương 11, cuốn ghi độ dốc và cuốn ghi diện tích. Hai cuốn ràng buộc nhau bằng hai quy tắc (định lý cơ bản của giải tích). Quy tắc thứ nhất: gom diện tích dưới một đường cong từ $c$ đến $x$, thì tại $x$ diện tích ấy tăng với độ dốc đúng bằng độ cao của đường cong ở đó. Quy tắc thứ hai: độ cao tại $x$ bằng độ cao tại $c$ cộng với diện tích dưới đường độ dốc từ $c$ đến $x$.

Hãy dùng quy tắc thứ hai cho từng mô hình. Các diện tích qua được giới hạn, vì các độ dốc có ngày chung, còn độ cao tại $c$ thì ổn định. Vậy bản vẽ cũng là một độ cao tại $c$ cộng với một diện tích, và đường cong phía trên diện tích ấy là giới hạn của các độ dốc. Theo quy tắc thứ nhất, đường cong này chính là độ dốc của bản vẽ.

Không bỏ được chỗ $c$. Mỗi ngày hãy nâng một tấm ván phẳng lên thêm một mét. Mọi độ dốc đều bằng 0, ngoan hết mức, nhưng độ cao thì chẳng ổn định ở đâu cả.

## Con đường đã đi

![Hình 6. Trước hết hãy hỏi về ngày chung. Độ cao có ngày chung thì cân nặng qua được. Độ dốc có ngày chung thì độ dốc qua được. Không có thì cân nặng có thể mất.](figs/06-vi.svg)

Cục đất được cất vào hộp. Trên bàn là đơn đặt hàng của viện bảo tàng: một ngọn đồi đắp bằng những lớp mỏng, mỗi ngày thêm một lớp, không có lớp cuối cùng. Chẳng ai đưa ra được bản vẽ của ngọn đồi ấy, mà không có bản vẽ thì cũng chẳng biết khe hở lớn nhất là bao nhiêu. Chỉ nhìn vào các lớp, liệu bác Vessolm có biết trước được rằng ngọn đồi sẽ nên hình nên dạng không?

## Bí mật toán học

> **Định lý (tích phân).** Cho $f_n$ liên tục trên $[a;b]$ và $f_n\to f$ hội tụ đều. Khi đó $\int_a^b f_n(x)\,dx\to\int_a^b f(x)\,dx$, vì hiệu của chúng nhiều nhất là $(b-a)\cdot\sup_{[a;b]}|f_n-f|$.
>
> **Hội tụ điểm thì chưa đủ.** Với các mái lều $g_n$, mọi tích phân bằng $1$, còn giới hạn điểm bằng $0$.
>
> **Định lý (đạo hàm).** Cho $f_n$ có đạo hàm liên tục trên $[a;b]$. Giả sử $f_n(c)$ hội tụ tại một điểm $c$ thuộc $[a;b]$, và $f_n'\to g$ hội tụ đều trên $[a;b]$. Khi đó $f_n$ hội tụ đều đến một hàm số khả vi $f$, và $f'=g$.
>
> **Các $f_n$ hội tụ đều thì chưa đủ cho đạo hàm.** $\frac{\sin(nx)}n\to0$ hội tụ đều, nhưng tại $x=0$ các đạo hàm $\cos(nx)$ không tiến về $0$.

Dấu tích phân cộng các độ cao dọc tấm ván, nên đó là cân nặng. Ký hiệu $f_n'$ là độ dốc của mô hình ngày $n$, tên trong sách là đạo hàm, còn $g$ là giới hạn của các độ dốc ấy. Ở định lý thứ nhất, lời hứa nói về độ cao. Ở định lý thứ hai, lời hứa nói về độ dốc. Định lý thứ nhất cần một tấm ván dài hữu hạn, vì trong cách chặn có thừa số $b-a$. Định lý thứ hai vẫn đúng khi bỏ chữ "liên tục" sau "đạo hàm", nhưng chứng minh dài hơn, và ta không đưa vào đây.

## Sổ tay của Alice

| Ý | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Cân nặng có thể mất | Cái tháp đi qua từng chỗ | Không đổi chỗ giới hạn và tích phân khi chưa có lý do |
| Tấm chăn | Khe hở lớn nhất nhân với chiều dài | Chặn sai số của một diện tích bằng một con số |
| Chiều dài hữu hạn | Tấm bánh trên chiếc bàn không có điểm cuối | Nhớ rằng sai số mỏng vẫn có thể nặng |
| Đủ, nhưng không phải lúc nào cũng cần | Tấm ván đã nạo, nặng $\frac{100}{n+1}$ kg | Không đọc ngược định lý |
| Độ dốc cần lời hứa riêng | Vết giũa: thấp mà vẫn dốc | Không đổi chỗ giới hạn và đạo hàm khi chưa có lý do |
| Từ độ dốc trở về độ cao | Một chỗ và một diện tích | Chứng minh định lý về độ dốc nhờ tấm chăn |

## Thử nghĩ xem

1. Ngày $n$, chân lều vẫn trải đến $\frac1n$ như trước, nhưng lều chỉ cao 2 xentimét. Các mô hình nặng bao nhiêu, bản vẽ nặng bao nhiêu, và có ngày chung không?
2. Một mô hình không chỗ nào cách bản vẽ quá 0,1 xentimét. Tấm ván dài 3 mét. Cân nặng chênh nhau nhiều nhất là bao nhiêu?
3. Ngày $n$, Oliver giũa tấm ván thành độ cao $\frac{\sin(nx)}{n^2}$. Lần này độ dốc có qua được đến giới hạn không?

::: {.answers}
**Lời giải.** 1. Cân nặng bằng một nửa chiều rộng nhân chiều cao, $\frac12\cdot\frac1n\cdot2=\frac1n$ kilôgam, và tiến về 0. Bản vẽ trống, nặng 0, nên hai bên khớp nhau. Nhưng ngày nào khe hở lớn nhất cũng là 2 xentimét, nên không có ngày chung. Lời hứa ấy là đủ chứ không phải là cần. 2. Nhiều nhất $0{,}1\cdot3=0{,}3$ kilôgam, vì một mét nhân một xentimét thì nặng một kilôgam. 3. Có. Độ dốc là $\frac{\cos(nx)}n$, độ lớn không quá $\frac1n$, nên các độ dốc có ngày chung và tiến về 0. Bản vẽ phẳng, độ dốc cũng bằng 0.
:::

## Ghi chú lịch sử

**Cân từng lớp.** Lấy tích phân một tổng vô hạn theo từng số hạng tức là đổi chỗ tích phân với giới hạn, và phải có lý do mới được làm. Năm 1885, nhà toán học người Ý Cesare Arzelà chứng minh một định lý cho phép làm như thế, dành cho chuỗi hàm số và tích phân Riemann. Hai năm trước đó, ông đã mô tả chính xác khi nào tổng của các hàm số liên tục là hàm số liên tục. Cả hai kết quả đều ra đời trong những năm ông làm giáo sư ở Bologna. Ông còn viết một cuốn sách đại số cho nhà trường, được dùng ở Ý gần ba mươi năm.

*Nguồn: "Cesare Arzelà", MacTutor History of Mathematics Archive.*
