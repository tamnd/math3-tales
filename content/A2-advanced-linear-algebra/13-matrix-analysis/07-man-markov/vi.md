---
title: Xáo bao lâu thì đều
form: 2
quote: "Nghe nói tôi vừa được xáo. Tôi không thấy gì cả."
by: "Lá bài nằm dưới cùng của cỗ bài"
---

Oliver xáo ba lần rồi chia bài, và không ai cầm bài lên. Chiều thứ Năm nào phòng ăn trưa của Xưởng Tối cũng có một ván bài, và từ ngày Oliver nhận việc xáo thì chẳng ai còn tin ván bài ấy nữa.

Cách xáo của cậu thế này: lấy lá trên cùng, nhét vào một chỗ nào đó trong cỗ, thế là một lần. Việc gì cũng muốn mình là người đầu tiên, nên xáo bài cậu cũng muốn xong trước. Trông lộn xộn lắm rồi mà, cậu bảo. Cô bé Alice, gặp gì cũng hỏi tại sao, muốn biết nhìn vào đâu mà biết cỗ bài đã đều, và phải xáo bao lâu thì mới đều. Giáo sư Abel già đặt chiếc bánh mì xuống. Ông nói cỗ bài 52 lá thì hơi lớn để bắt đầu, nhưng ở đây có sẵn bướm đêm.

## Bướm đêm trong hai phòng

Dưới Thung lũng Cỗ Máy, bướm đêm sống trong hai phòng. Mỗi đêm, chín phần mười số bướm ở phòng trái ở lại, một phần mười bay sang phòng phải. Từ phòng phải, một phần năm bay sang phòng trái, còn bốn phần năm ở lại. Đây lại là một tấm biển, tức là một ma trận. Nó nhận tỉ lệ bướm ở hai phòng và trả lời bằng tỉ lệ của đêm hôm sau:

$$P=\begin{pmatrix}0{,}9&0{,}2\\0{,}1&0{,}8\end{pmatrix}$$

Không số nào âm, và mỗi cột có tổng bằng $1$, vì không con bướm nào biến mất. Tấm biển như thế gọi là **ma trận ngẫu nhiên**, còn quá trình này là một **xích Markov**.

![Hình 1. Hai phòng. Mỗi mũi tên cho biết trong một đêm bao nhiêu phần số bướm bay đi hoặc ở lại. Với mười hai con bướm, trạng thái dừng là 8 con bên trái và 4 con bên phải.](figs/01-vi.svg)

Mọi số trên tấm biển đều dương. Vậy theo truyện 13.6, tấm biển giữ nguyên đúng một hướng gồm toàn số dương, và bắt đầu từ đâu thì cũng về hướng ấy. Ở đây hướng ấy là $\mathbf q=\left(\frac23;\frac13\right)$, vì $0{,}9\cdot\frac23+0{,}2\cdot\frac13=\frac23$. Đó là trạng thái dừng: số bướm bay sang phải đúng bằng số bướm bay sang trái. Bây giờ cho tất cả bướm bắt đầu ở phòng trái.

| Đêm | Tỉ lệ ở phòng trái | Phần thừa ở phòng trái |
|---:|---:|---:|
| 0 | 1 | 0,333 |
| 1 | 0,9 | 0,233 |
| 2 | 0,83 | 0,163 |
| 3 | 0,781 | 0,114 |
| 4 | 0,747 | 0,080 |

Oliver hỏi đêm thứ mấy thì đúng hẳn. Chẳng đêm nào đúng hẳn cả. Nhưng hãy nhìn cột cuối: mỗi số bằng $0{,}7$ lần số ngay trên nó. Vậy sau $k$ đêm, phần bướm ở nhầm phòng là $\frac13\cdot0{,}7^k$. Alice đặt lại câu hỏi cho tốt hơn: sau bao nhiêu đêm thì trong một nghìn con, số ở nhầm phòng chưa đến một con? Sau 17 đêm, vì $\frac13\cdot0{,}7^{17}$ vào khoảng $0{,}0008$, còn với $16$ đêm thì vẫn là $0{,}0011$.

![Hình 2. Tỉ lệ ở phòng trái giảm dần về hai phần ba. Phần màu cam là phần còn thừa, cột sau bằng 0,7 lần cột trước.](figs/02-vi.svg)

## Số 0,7 từ đâu ra

Hiệu của hai cách phân bố bướm luôn có tổng bằng $0$: bên này thừa bao nhiêu thì bên kia thiếu bấy nhiêu. Lúc đầu, hiệu so với $\mathbf q$ là $\frac13(1;-1)$. Cho tấm biển tác động lên $(1;-1)$, ta được $(0{,}9-0{,}2;\ 0{,}1-0{,}8)=(0{,}7;\ -0{,}7)$. Vậy $(1;-1)$ là một vector riêng, và $0{,}7$ là trị riêng của nó, trị riêng thứ hai của tấm biển. Trị riêng thứ nhất là $1$, đi với $\mathbf q$.

Nhiều phòng hơn thì cũng thế. Cú đẩy nào cũng bằng $\mathbf q$ cộng với một hiệu có tổng bằng $0$. Tấm biển giữ nguyên $\mathbf q$, và biến một hiệu có tổng bằng $0$ thành một hiệu khác cũng có tổng bằng $0$. Giả sử có một lũy thừa của tấm biển gồm toàn số dương, tức là tấm biển nguyên thủy như đã gọi ở truyện 13.6. Khi đó $1$ là trị riêng đơn, $\mathbf q$ đã dùng mất nó, và mọi trị riêng khác có cỡ nhỏ hơn $1$. Gọi $\gamma$ là cỡ lớn nhất trong số đó. Truyện 13.2 đã cho thấy các lũy thừa làm gì: về lâu dài, mỗi bước phần sai lệch co lại chừng $\gamma$ lần.

Điều đáng kể là $\gamma$ còn cách $1$ bao xa. Số $1-\gamma$ gọi là **khoảng hở phổ**. Nếu nó nhỏ, cần khoảng $\frac1{1-\gamma}$ bước để phần sai lệch giảm đi $2{,}7$ lần, tức là $e$ lần. Khoảng hở hẹp đi một nửa thì phải đợi lâu gấp đôi.

## Hai vòng đèn

Dunmirra, đốc công của xưởng, cũng có một câu hỏi về mấy vòng đèn của bà. Ở một hành lang có $8$ ngọn đèn treo thành vòng, ở hành lang khác có $16$ ngọn. Chập tối, tất cả bướm của hành lang đậu ở một ngọn đèn. Mỗi nhịp, một nửa nằm nghỉ, một phần tư bay sang ngọn đèn kề bên trái, một phần tư bay sang ngọn đèn kề bên phải. Bao giờ thì chúng trải đều?

Đèn nhiều gấp đôi thì lâu gấp đôi, Oliver nói. Nghe có lý, và Alice ngồi đếm.

| Số đèn | $\gamma$ | Khoảng hở | Số nhịp để phần lạc chỗ xuống dưới $\frac1{100}$ |
|---:|---:|---:|---:|
| 8 | 0,854 | 0,146 | 26 |
| 16 | 0,962 | 0,038 | 107 |

Lạc chỗ là những con phải chuyển sang đèn khác thì tất cả mới đều. Lâu hơn đến khoảng bốn lần. Con bướm bay không định trước thường quay lại chỗ vừa rời đi, nên muốn đi xa gấp đôi thì cần số nhịp gấp chừng bốn. Tấm biển cũng nói như vậy. Phần sai lệch sống dai nhất là một làn sóng, có đỉnh ở một phía của vòng đèn và đáy ở phía đối diện, tại ngọn đèn $j$ nó bằng $\cos\frac{2\pi j}n$. Với làn sóng ấy, trung bình của hai đèn kề bên bằng $\cos\frac{2\pi}n$ lần giá trị tại chính ngọn đèn. Vậy mỗi nhịp nhân nó với

$$\gamma=\tfrac12+\tfrac12\cos\tfrac{2\pi}n$$

Với $n=8$, số này bằng $\frac12+\frac12\cdot0{,}707=0{,}854$. Vòng càng dài thì sóng càng thoải, và mỗi nhịp càng khó san phẳng nó.

![Hình 3. Hai vòng đèn sau 10 nhịp, lúc đầu mọi con bướm đều ở ngọn trên cùng. Chấm càng to thì càng nhiều bướm. Ở vòng nhỏ, đèn nào cũng đã có kha khá bướm. Ở vòng lớn, hầu như chưa con nào đến được ngọn đèn thấp nhất.](figs/03-vi.svg)

![Hình 4. Phần lạc chỗ của hai vòng đèn. Trên thang đo, mỗi vạch bằng một phần mười vạch ngay trên nó, nên giảm theo một hệ số không đổi thì thành đường thẳng. Đường của vòng lớn thoải hơn chừng bốn lần.](figs/04-vi.svg)

## Ủy ban Không Làm Gì

Alice nghĩ ra cách đỡ tốn thời gian. Mỗi nhịp có một nửa số bướm nằm nghỉ. Nếu không con nào nghỉ thì mọi việc sẽ nhanh gấp đôi.

Oliver phản đối. Cậu phản đối trong tư thế nằm dài trên ghế băng, với tư cách chủ tịch kiêm ủy viên duy nhất của Ủy ban Không Làm Gì mà cậu vừa thành lập. Nghỉ ngơi là việc có ích, cậu nói, không tin thì thử đi.

Cô thử với vòng $8$ đèn, đánh số từ $0$ đến $7$. Lúc đầu, mọi con bướm ở đèn số $0$. Sau một nhịp chúng ở các đèn $1$ và $7$, sau hai nhịp ở các đèn $0$, $2$ và $6$. Mỗi lần bay đều đi từ đèn số chẵn sang đèn số lẻ, hoặc từ đèn số lẻ sang đèn số chẵn. Vậy sau mỗi nhịp luôn có một nửa số đèn bỏ trống, và ít nhất một nửa số bướm lạc chỗ, mãi mãi như thế.

![Hình 5. Tám ngọn đèn khi không con nào nghỉ, sau 10 nhịp và sau 11 nhịp. Bướm ở cả các đèn số chẵn, rồi lại ở cả các đèn số lẻ.](figs/05-vi.svg)

Nhìn tấm biển cũng thấy. Cú đẩy có $1$ ở các đèn số chẵn và $-1$ ở các đèn số lẻ thì cứ mỗi nhịp lại đổi dấu. Trị riêng của nó là $-1$, có cỡ bằng đúng $1$, nên chẳng có gì co lại. Tấm biển này bất khả quy, vì từ đèn nào cũng đến được mọi đèn, nhưng nó không nguyên thủy.

Bây giờ cho một nửa nằm nghỉ. Khi ấy mỗi trị riêng $\lambda$ trở thành $\frac12+\frac12\lambda$, trung bình của $1$ và $\lambda$. Số $1$ vẫn là $1$, còn $-1$ thành $0$. Thứ không bao giờ chịu yên bỗng biến mất chỉ sau một nhịp. Cách này dùng được cho mọi xích Markov bất khả quy, mà trạng thái dừng vẫn như cũ. Ngài chủ tịch đã đúng, và chỉ mình ngài là không ngạc nhiên. Nhưng nghỉ ngơi cũng có giá của nó: bướm trong hai phòng lúc nãy, không nghỉ vẫn ổn định được, mà nghỉ thì chỉ chậm thêm.

## Ba lá bài

Giờ đến cỗ bài. Giáo sư chỉ lấy ba lá A, B và C. Có sáu cách xếp thứ tự, và mỗi cách xếp đóng vai một "phòng". Mỗi lần xáo theo đúng kiểu Oliver: lấy lá trên cùng, đặt lại vào trên cùng, vào giữa hoặc xuống dưới cùng, mỗi chỗ có cơ hội một phần ba. Sau $k$ lần xáo có $3^k$ khả năng ngang nhau, và ta đếm được mỗi khả năng dẫn đến đâu.

| Số lần xáo | ABC | ACB | BAC | BCA | CAB | CBA | Phần lạc chỗ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | $\frac56$ |
| 1 | 1 | 0 | 1 | 1 | 0 | 0 | $\frac12$ |
| 2 | 2 | 1 | 2 | 2 | 1 | 1 | $\frac16$ |
| 3 | 5 | 4 | 5 | 5 | 4 | 4 | $\frac1{18}$ |
| 4 | 14 | 13 | 14 | 14 | 13 | 13 | $\frac1{54}$ |

![Hình 6. Xác suất của sáu thứ tự sau 0 đến 3 lần xáo. Đường kẻ ngang là một phần sáu.](figs/06-vi.svg)

Kể từ lần xáo đầu tiên, phần lạc chỗ mỗi lần chỉ còn $\frac13$, và đó chính là trị riêng thứ hai. Vậy với ba lá thì xáo ba lần cũng tạm được. Với $n$ lá, trị riêng thứ hai của kiểu xáo này là $\frac{n-2}n$. Điều này ta tin mà chưa chứng minh, còn với bốn lá thì các phép tính của chúng tôi khớp. Với $52$ lá, đó là $\frac{50}{52}$, và khoảng hở là $\frac1{26}$. Ngay cả ở chặng cuối, phải xáo chừng $26$ lần thì sai lệch mới giảm đi $2{,}7$ lần. Mà còn phải đi đến được chặng cuối đã, vì số thứ tự của cỗ bài nhiều đến mức $67$ chữ số không đủ để viết.

Riêng chuyện xáo ba lần thì chẳng cần đến trị riêng nào. Oliver mới dời nhiều nhất ba lá. Giáo sư lật cả cỗ ra xem, và $49$ lá còn lại vẫn theo đúng thứ tự mà ván trước để lại.

## Con đường đã đi

![Hình 7. Từ một cỗ bài trông có vẻ đều đến một con số cho biết bao giờ thì đều.](figs/07-vi.svg)

::: {.verse}
**Biên bản của Ủy ban**

| Đàn kia nhịp nhịp đều bay,
|     Chẵn rồi lại lẻ, đêm ngày long đong.
| Đàn này vừa nghỉ vừa rong,
|     Ít lâu đã trải khắp vòng, đều nhau.
|
| Ủy ban kết luận một câu:
|     Biết ngồi nghỉ cánh, trước sau cũng thành.
:::

Cuối cùng mọi người vẫn chơi, với ba lá bài và bốn lần xáo. Oliver thua con bướm đậu trên chụp đèn, ít ra là cậu kể như vậy. Alice bỏ ba lá bài vào túi. Ba lá bài, một vòng tám ngọn đèn, một tấm biển bốn con số: trong căn phòng dội tiếng này chẳng có thứ gì lớn hơn thế. Đem về nhà thì bao nhiêu thứ trong số ấy bày vừa một cái bàn bếp?

## Bí mật toán học

> **Tốc độ của xích Markov.** Cho $P$ là ma trận ngẫu nhiên (không phần tử nào âm, mỗi cột có tổng bằng 1) và nguyên thủy, với trạng thái dừng $\mathbf q$. Gọi $\gamma$ là cỡ lớn nhất của các trị riêng khác trị riêng đơn 1. Khi đó $\gamma<1$. Đặt $\mathbf 1=(1;\dots;1)$ và $Q=P-\mathbf q\,\mathbf 1^{\mathsf T}$. Với mọi điểm xuất phát $\mathbf x$ có tổng bằng 1 và không có số âm, và mọi $k\ge1$:
> $$P^k\mathbf x-\mathbf q=Q^k\mathbf x\qquad\lim_{k\to\infty}\lVert Q^k\rVert^{1/k}=\gamma$$
>
> **Khoảng hở phổ.** Là số $1-\gamma$. Về lâu dài, chừng $\frac1{1-\gamma}$ bước, hoặc ít hơn, chia khoảng cách đến $\mathbf q$ cho $e$.
>
> **Nghỉ một nửa.** Nếu $P$ chỉ bất khả quy thì nó vẫn có đúng một trạng thái dừng, nhưng $P^k\mathbf x$ có thể không tiến về đó. Với $\frac12(I+P)$ thì có, và trạng thái dừng vẫn như cũ.

Cách đọc các ký hiệu: $\mathbf q\,\mathbf 1^{\mathsf T}$ là ma trận mà cột nào cũng là $\mathbf q$. Nó biến ngay mọi điểm xuất phát có tổng bằng 1 thành $\mathbf q$, vậy $Q$ là phần việc còn lại của $P$. Hai vạch kép là một chuẩn bất kỳ của ma trận, miễn là chuẩn ấy đi với một cây thước đo cú đẩy.

Vì sao $P^k=\mathbf q\,\mathbf 1^{\mathsf T}+Q^k$? Vì $P\mathbf q=\mathbf q$ và $\mathbf 1^{\mathsf T}P=\mathbf 1^{\mathsf T}$, nên nhân $\mathbf q\,\mathbf 1^{\mathsf T}$ với $Q$ theo thứ tự nào cũng được ma trận $0$, và không có gì trộn lẫn. Các trị riêng của $Q$ là các trị riêng của $P$, trong đó một số $1$ được thay bằng $0$. Vậy bán kính phổ của $Q$ là $\gamma$, và công thức Gelfand ở truyện 13.2 cho ta giới hạn. Nếu $P$ không có cơ sở gồm các vector riêng, có lúc phần sai lệch co chậm hơn $\gamma^k$, nhưng không chậm hơn $(\gamma+\varepsilon)^k$ nhân với một hằng số, với mỗi $\varepsilon>0$. Còn $\frac12(I+P)$ nguyên thủy vì con bướm được phép nghỉ, đã đến được một ngọn đèn ở nhịp nào thì cũng có mặt ở đó được vào mọi nhịp sau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trạng thái dừng | Bướm bay sang trái nhiều bằng bay sang phải | Biết cuối cùng đi về đâu |
| Trị riêng thứ hai | Mỗi đêm phần sai còn lại 0,7 | Biết đi nhanh hay chậm |
| Khoảng hở phổ | Làn sóng thoải trên vòng đèn dài | Ước lượng phải đợi bao lâu |
| Phần lạc chỗ | Những con bướm còn phải chuyển đèn | Nói rõ thế nào là "đủ đều" |
| Nghỉ một nửa | Ủy ban Không Làm Gì | Chữa cho xích cứ luân phiên mãi |
| Xáo bài | Đi dạo qua các thứ tự của cỗ bài | Quyết định lúc nào chia bài được |

## Thử nghĩ xem

1. Ở hai phòng khác, mỗi đêm một nửa số bướm bên trái bay đi, và một phần tư số bướm bên phải bay đi. Hãy tìm trạng thái dừng và trị riêng thứ hai. Sau bao nhiêu đêm thì sai lệch còn chưa đến một phần nghìn lúc đầu?
2. Bốn ngọn đèn treo thành vòng, mỗi nhịp một nửa số bướm nằm nghỉ. $\gamma$ bằng bao nhiêu? Nếu không con nào nghỉ thì hỏng ở đâu?
3. Một cỗ bài có 10 lá, và Oliver xáo theo kiểu của cậu. Trị riêng thứ hai bằng bao nhiêu, và về lâu dài cần chừng bao nhiêu lần xáo để sai lệch giảm đi $2{,}7$ lần?

::: {.answers}
**Lời giải.** 1. Trạng thái dừng là $\left(\frac13;\frac23\right)$, vì khi ấy mỗi chiều có một phần sáu bay đi. Tấm biển có hai cột $\frac12$, $\frac12$ và $\frac14$, $\frac34$, và nó biến $(1;-1)$ thành $\frac14(1;-1)$. Vì $4^5=1024$, năm đêm là đủ. 2. $\gamma=\frac12+\frac12\cos\frac{2\pi}4=\frac12$. Nếu không con nào nghỉ, mọi con bướm lúc thì ở các đèn số chẵn, lúc thì ở các đèn số lẻ, và không bao giờ ổn định. 3. Bằng $\frac8{10}$. Khoảng hở là $\frac15$, vậy chừng 5 lần xáo.
:::

## Ghi chú lịch sử

**Bảy lần.** Năm 14 tuổi, Persi Diaconis bỏ nhà đi theo một bậc thầy về ảo thuật bằng tay, rồi trở thành nhà ảo thuật chuyên nghiệp. Năm 24 tuổi ông mới bắt đầu theo học các lớp đại học, để biết cách tính xác suất trong các trò cờ bạc. Năm 1992, ông và Dave Bayer chứng minh rằng cần chừng bảy lần xáo kiểu thông thường, chia đôi cỗ bài rồi cho hai nửa cài vào nhau, thì bài mới đều. Còn một cách xáo khác là dùng hai tay xoa các lá bài trên mặt bàn. Cách ấy mất bao lâu thì cho đến năm 2015, khi bài báo này ra đời, vẫn chưa ai biết.

*Nguồn: Erica Klarreich, bài viết về Persi Diaconis, Quanta Magazine, ngày 14 tháng 4 năm 2015.*

**Những cái xích không để làm gì.** Andrei Markov xây dựng lý thuyết về các xích như một công trình toán học thuần túy, không nghĩ đến ứng dụng vật lý nào. Ông có đem nó áp dụng cho những xích hai trạng thái, nhưng không phải hai căn phòng mà là hai loại chữ: nguyên âm và phụ âm trong các văn bản văn học, vì ông thích thơ. Năm 1923, Norbert Wiener là người đầu tiên khảo sát chặt chẽ một quá trình Markov liên tục. Đến những năm 1930, Andrei Kolmogorov đặt nền móng cho một lý thuyết tổng quát.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Andrei Andreyevich Markov", MacTutor History of Mathematics, Đại học St Andrews.*
