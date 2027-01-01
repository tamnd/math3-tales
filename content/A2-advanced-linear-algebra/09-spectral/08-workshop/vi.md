---
title: Thứ Bảy ở xưởng tiện
form: 2
quote: "Mọi dụng cụ dùng xong phải trả về chỗ cũ. Cốc là dụng cụ. Trà trong cốc hồi sáng cũng vậy."
by: "Tờ giấy dán ở cửa xưởng tiện"
---

Thứ Bảy máy tiện được nghỉ. Dây đai buông lỏng, hai cây ê ke treo trên tường, còn bác thợ tiện đi mua trà. Bác để ngỏ cửa. Dưới ngọn đèn có hai cái thanh buộc vuông góc, một khối gỗ lập phương và một chồng giấy. Ai vào đây cũng được thử.

## Phòng thí nghiệm

### 1. Hai thanh và bốn con số

Tấm biển của một cỗ máy tùy thuộc vào những thanh mà ta dùng để đo. Ở đây hai thanh cùng xoay, lúc nào cũng vuông góc, và bốn số trên tấm biển thay đổi theo. Hai số không nằm trên đường chéo chính đứng ở hai ô góc. Nếu cả hai ô góc đều bằng $0$ thì bộ gá tốt và mặt trà phẳng lặng. Có bốn tấm biển để thử:

$$\begin{pmatrix}2&1\\1&2\end{pmatrix}\qquad\begin{pmatrix}1&1\\0&2\end{pmatrix}\qquad\begin{pmatrix}1&1\\-1&3\end{pmatrix}\qquad\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

::: {.play #tied-rods}
![](figs/01-vi.svg)

**Với tấm biển nào trong bốn tấm thì cả hai ô góc có thể cùng bằng 0?** Hãy nói to điều bạn đoán, chọn một tấm biển rồi xoay hai thanh.

Trên giấy thì làm như sau. Vẽ hai thanh $\mathbf q_1$ và $\mathbf q_2$ dài $1$, ở một góc nào đó. Tính hai câu trả lời $A\mathbf q_1$ và $A\mathbf q_2$. Ô góc trên là tích vô hướng của $\mathbf q_1$ với $A\mathbf q_2$, ô góc dưới là tích vô hướng của $\mathbf q_2$ với $A\mathbf q_1$. Xoay hai thanh thêm $15$ độ rồi làm lại.
:::

Kết quả như sau. Hãy đoán rồi mới đọc.

| Tấm biển | Ô góc trên bằng 0 ở | Ô góc dưới bằng 0 ở | Ô trên trừ ô dưới |
|---|---|---|---:|
| $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | 45°, 135° | 45°, 135° | $0$ |
| $\begin{pmatrix}1&1\\0&2\end{pmatrix}$ | 90°, 135° | 0°, 45°, 180° | $1$ |
| $\begin{pmatrix}1&1\\-1&3\end{pmatrix}$ | 135° | 45° | $2$ |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | không bao giờ | không bao giờ | $-2$ |

Chỉ tấm thứ nhất. Cột cuối cho biết lý do. Hiệu của hai số ở hai ô góc thì ở vị trí nào cũng như nhau, nên cả hai chỉ cùng bằng $0$ được nếu ngay từ đầu hiệu ấy bằng $0$, mà như thế tấm biển phải đối xứng.

Vì sao hiệu ấy không đổi? Hãy tách tấm biển thành một tấm đối xứng và một bội số của phép quay góc vuông, chẳng hạn

$$\begin{pmatrix}1&1\\0&2\end{pmatrix}=\begin{pmatrix}1&\tfrac12\\\tfrac12&2\end{pmatrix}-\tfrac12\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

Với mọi bộ thanh vuông góc, phần đối xứng có hai ô góc bằng nhau, nên không góp gì vào hiệu. Còn phép quay góc vuông thì nhìn từ hướng nào cũng thế. Phần nó góp vào hiệu lúc nào cũng là $\frac12-\left(-\frac12\right)=1$.

Còn hai thứ nữa không đổi khi hai thanh xoay: tổng trên đường chéo chính, và tổng bình phương của cả bốn số. Ở chỗ ô góc dưới bằng $0$, thanh thứ nhất nằm trên một đường mà cỗ máy giữ nguyên. Tấm thứ hai có hai đường như thế, ở $0$ độ và ở $45$ độ. Hai đường ấy không vuông góc, và đó chính là cái phôi cứ đảo.

Phép quay góc vuông thì có dấu phấn, mà hai ô góc chẳng bao giờ bằng $0$. Ở vị trí nào chúng cũng là $-1$ và $1$. Muốn có số $0$ ở đó thì phải dùng những thanh có số biết quay, mà trên bàn thì xoay mãi cũng chẳng ra.

### 2. Một khối lập phương quay hai lần

Bạn cần một khối lập phương, chẳng hạn con xúc xắc, viên đường, hoặc miếng pho mát cắt thật khéo. Hãy nhìn nó từ phía góc trước bên trái, sao cho thấy ba mặt. Viết $A$ ở mặt trên, $B$ ở mặt trước, $C$ ở mặt bên trái. Mỗi vòng có hai động tác. Trước hết lật khối về phía xa bạn, để mặt trước lên thành mặt trên. Sau đó xoay nó trên mặt bàn một góc vuông sang trái, ngược chiều kim đồng hồ nếu nhìn từ trên xuống. Mỗi động tác là một phần tư vòng quay. Phải mất mấy vòng thì khối lập phương lại nằm như lúc đầu?

![Hình 1. Khối lập phương nhìn từ góc trước bên trái, lúc đầu và sau một, hai, ba vòng.](figs/02-vi.svg)

| | Mặt trên | Mặt trước | Mặt trái |
|---|---|---|---|
| Lúc đầu | A | B | C |
| sau 1 vòng | B | C | A |
| sau 2 vòng | C | A | B |
| sau 3 vòng | A | B | C |

Nghe đến một phần tư, ta dễ buột miệng nói bốn. Nhưng chỉ cần ba. Cái đỉnh chung của ba mặt không hề rời chỗ, còn ba mặt thì đi vòng quanh nó, như mũ, ê ke và cốc đi vòng quanh ba cái đinh. Hai phép quay một phần tư, nối tiếp nhau, thành một phép quay một phần ba, quanh đường thẳng đi qua đỉnh này và đỉnh đối diện. Phép quay nào của không gian cũng có một đường như thế. Ba con số của nó có độ lớn $1$ và tích bằng $1$. Nếu có một số không thực thì số liên hợp của nó cũng có mặt, tích của hai số ấy là $1$, nên số thứ ba là $1$. Nếu cả ba đều thực thì mỗi số là $1$ hoặc $-1$, và vì tích bằng $1$ nên không thể cả ba cùng là $-1$.

### 3. Hình tròn trên chồng giấy

Bạn cần cả một ram giấy in ($500$ tờ, cao khoảng $5$ xăng-ti-mét), hoặc một chồng quân bài cao chừng ấy, một cây bút chì và một vật tròn. Ép chặt chồng giấy rồi vẽ lên mặt bên của nó một hình tròn, càng lớn càng tốt, nhớ đánh dấu tâm. Sau đó lấy một quyển sách phẳng đẩy cho chồng giấy xiên đi, sao cho tờ nào cũng trượt xa hơn tờ dưới nó một chút. Dừng lại khi tờ trên cùng đã trượt được một quãng bằng chiều cao của chồng. Cỗ máy này là phép trượt $\begin{pmatrix}1&1\\0&1\end{pmatrix}$. Hình tròn đã thành quả trứng. Quả trứng dài gấp mấy lần bề ngang?

![Hình 2. Mặt bên của chồng giấy trước và sau khi đẩy. Chữ thập trong hình tròn là chữ thập có hai cánh đi ra vẫn vuông góc.](figs/03-vi.svg)

Hãy đo đường dài nhất và đường ngắn nhất đi qua tâm. Nếu hình tròn rộng $4$ xăng-ti-mét thì bạn đo được khoảng $6{,}5$ và $2{,}5$. Vậy hai số kéo giãn vào khoảng $1{,}62$ và $0{,}62$, và chiều dài quả trứng gấp khoảng $2{,}6$ lần bề ngang. Tính ra cũng thế: cỗ máy rồi đến máy bạn cho $\begin{pmatrix}1&1\\1&2\end{pmatrix}$, tấm này có hai số $2{,}618$ và $0{,}382$, mà căn bậc hai của chúng là $1{,}618$ và $0{,}618$. Tích của hai số kéo giãn bằng $1$, vì không ai thêm giấy vào, cũng chẳng ai lấy giấy ra.

Trong hình tròn này cũng có một chữ thập mà vào quả trứng vẫn còn vuông góc. Muốn tìm nó, hãy vẽ hai trục của quả trứng, đẩy chồng giấy đứng thẳng lại, rồi xem hai trục ấy đã đi đâu. Trong hình tròn, cánh dài đứng ở $58{,}3$ độ, còn trong quả trứng nó nằm ở $31{,}7$ độ. Cỗ máy này không có dấu phấn, lại chỉ giữ nguyên một đường, thế mà nó cũng là một phép kéo giãn rồi đến một phép quay sang phải, chừng $26{,}6$ độ.

## Câu đố

Mấy câu đầu thì dễ. Với hai câu cuối, bạn nên kéo ghế ngồi.

1. Trong bốn cỗ máy sau, những máy nào có dấu phấn? Những máy nào tự liên hợp, những máy nào unita? $\begin{pmatrix}1&1\\-1&1\end{pmatrix}$, $\begin{pmatrix}1&1\\0&2\end{pmatrix}$, $\begin{pmatrix}0&i\\i&0\end{pmatrix}$, $\begin{pmatrix}2&1+i\\1-i&3\end{pmatrix}$.
2. Tấm biển $\begin{pmatrix}1&2\\-2&5\end{pmatrix}$ giữ nguyên đường của $(1,1)$. Hãy đặt thanh thứ nhất ở đó và thanh thứ hai vuông góc với nó. Lúc này tấm biển ghi gì? Thử lại bằng tổng bình phương.
3. Những máy nào sau đây không âm? $\begin{pmatrix}1&2\\2&1\end{pmatrix}$, $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$, $\begin{pmatrix}1&i\\-i&1\end{pmatrix}$, $\begin{pmatrix}0&0\\0&-1\end{pmatrix}$.
4. Một cỗ máy tự liên hợp, dùng năm lần liền, thì không làm gì cú đẩy nào cả. Dùng một lần thì nó làm gì?
5. Ba cái cốc đứng thành vòng, có $6$, $0$ và $0$ thìa đường. Sau mỗi lượt, mỗi cốc nhận trung bình của hai cốc bên cạnh. Hãy tìm một bộ gá tốt của cỗ máy này, hoặc ít nhất là các số của nó. Sau mười lượt, mỗi cốc còn cách số $2$ bao nhiêu?
6. Trong thí nghiệm thứ hai, hãy làm hai động tác theo thứ tự kia: xoay trên mặt bàn trước, lật sau. Bây giờ những đỉnh nào của khối lập phương đứng yên?
7. Cỗ máy $\begin{pmatrix}2&2\\-1&1\end{pmatrix}$ không có dấu. Hãy tìm một chữ thập vuông góc đi vào mà đi ra vẫn vuông góc, cùng hai số kéo giãn.
8. Những cỗ máy nào vừa không âm vừa giữ nguyên mọi độ dài?
9. Một cỗ máy có dấu mang các số $1$, $i$ và $-1$ trên ba thanh của một bộ gá tốt. Với những cú đẩy nào có độ dài $1$ thì đồng hồ chỉ số $0$?

::: {.answers}
**Lời giải.**

1. Tất cả, trừ máy thứ hai. Máy thứ ba unita, máy thứ tư tự liên hợp. Máy thứ nhất thì không thuộc loại nào trong hai loại ấy, vì nó kéo giãn $\sqrt2$ lần và quay $45$ độ.
2. Nó ghi $\begin{pmatrix}3&4\\0&3\end{pmatrix}$, và $1+4+4+25=34=9+16+9$. Hiệu của hai số ở hai ô góc trước là $4$, nay vẫn là $4$.
3. Máy thứ hai, với hai số $1$ và $3$, và máy thứ ba, với $2$ và $0$. Máy thứ nhất có số $-1$, máy thứ tư cũng vậy.
4. Cũng không làm gì. Trên các thanh của mình, nó có những số thực với lũy thừa bậc năm bằng $1$, mà số thực như thế chỉ có $1$.
5. Phép bước sang một cốc có số $z$ với $z^3=1$, còn cỗ máy có số $\frac12(z+z^2)$. Đó là $1$ trên $(1,1,1)$, và $-\frac12$ trên mọi cú đẩy vuông góc với nó. Lúc đầu ba cốc lệch khỏi trung bình $2$ là $4$, $-2$ và $-2$. Sau mười lượt, các độ lệch ấy được nhân với $\left(-\frac12\right)^{10}=\frac1{1024}$. Thế là cốc thứ nhất còn hơn $2$ là $\frac4{1024}$, khoảng $0{,}004$, hai cốc kia kém $2$ là $\frac2{1024}$, khoảng $0{,}002$.
6. Đỉnh phía trên, bên trái, ở mặt sau, và đỉnh đối diện với nó, phía dưới, bên phải, ở mặt trước. Vẫn phải mất ba vòng.
7. $(1,1)$ thành $(4,0)$ và $(1,-1)$ thành $(0,-2)$. Độ dài tăng từ $\sqrt2$ lên $4$ và từ $\sqrt2$ lên $2$, nên hai số kéo giãn là $2\sqrt2$ và $\sqrt2$.
8. Chỉ cỗ máy chẳng làm gì. Các số của nó từ $0$ trở lên và có độ lớn $1$. Vậy trong các phép kéo giãn và các phép giữ độ dài, chỉ có máy này là chung.
9. Gọi $a$, $b$, $c$ là bình phương độ dài của ba mảnh. Tổng của chúng là $1$, và đồng hồ chỉ $a+ib-c$. Số này bằng $0$ chỉ khi $b=0$ và $a=c=\frac12$. Vậy trên thanh thứ hai không được có gì, còn hai mảnh trên hai thanh kia dài bằng nhau.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải dè chừng |
|---|---|---|
| Lúc nào cũng có được cái gì? | Một bộ thanh vuông góc mà theo nó tấm biển là tam giác trên | Nếu có trị riêng không thực thì phải dùng số phức |
| Máy nào có bộ gá tốt gồm những đường máy giữ nguyên? | Các máy chuẩn tắc, $T^{*}T=TT^{*}$ | Tổng của hai máy chuẩn tắc chưa chắc đã chuẩn tắc |
| Nếu chỉ dùng số thực thì sao? | Tự liên hợp: toàn đường thẳng. Chuẩn tắc: đường thẳng, và mặt phẳng có kéo giãn kèm phép quay | Phép quay góc vuông không giữ nguyên đường thực nào |
| Một bộ gá có dùng được cho cả thùng không? | Được, nếu máy nào cũng chuẩn tắc và hai máy bất kỳ giao hoán | Khi có các số bằng nhau thì đừng vội chọn thanh |
| Khi nào một máy có căn bậc hai không âm? | Khi nó không âm, và lúc ấy có đúng một căn | Có thể còn nhiều căn bậc hai khác |
| Các máy còn lại thì được gì? | $T=U\,P$, một chữ thập vào, một chữ thập khác ra | $U$ chỉ duy nhất khi máy không ép bẹp thứ gì |

::: {.verse}
**Cách hỏi của bác thợ tiện**

| Chẳng hỏi phôi mấy cân,
| Chẳng hỏi đúc nơi nào,
| Bác gõ nhẹ ba lần
| Rồi đặt ê ke vào.
|
| Máy giữ hai đường thẳng
| Vuông góc từ ban đầu
| Thì mặt trà phẳng lặng,
| Bác nhấp, chẳng chờ lâu.
|
| Không giữ cũng chẳng sao,
| Bác không hề kêu ca.
| Một ê ke lối vào,
| Một ê ke lối ra.
:::

## Cánh cửa tiếp theo

Năm giờ chiều, bác thợ tiện mang trà về. Như mọi buổi chiều, bác treo mũ lên đinh rồi nhìn xem trên bàn thợ có gì. Ở đó có tấm biển ghi $2$ và $1$ trên $1$ và $2$, nằm đấy đã cả tuần. Trên tấm biển đặt cái đồng hồ đo tích vô hướng của một cú đẩy với câu trả lời của nó, và Alice vẫn đang đọc các số: $2$ với $(1,0)$, $6$ với $(1,1)$.

"Cháu tắt máy rồi còn gì," bác thợ tiện nói. "Có thứ gì chạy qua đấy nữa đâu."

Đúng là chẳng có gì chạy qua. Các cú đẩy nằm trên bàn, cái nào ở chỗ cái ấy, không cái nào nhúc nhích. Thế mà tấm biển vẫn cho mỗi cú đẩy một con số. Trên máy tiện, tấm biển làm mọi thứ chuyển động. Nếu cũng tấm biển ấy không làm gì chuyển động mà chỉ đo thì sao?
