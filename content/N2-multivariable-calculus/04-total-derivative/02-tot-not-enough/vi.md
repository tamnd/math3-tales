---
title: Mô hình thạch cao
form: 2
quote: "Chúng tôi đã thử hai lần và thấy bằng phẳng. Chén trà không được hỏi ý kiến."
by: "Trụ sở chính hãng Edmund & Sons, trích thư gửi chi nhánh Đỉnh Núi"
---

Trên gói hàng của trụ sở chính có dán nhãn: BẰNG PHẲNG. ĐÃ THỬ HAI LẦN. XIN ĐỂ MẶT NÀY LÊN TRÊN.

Ông Edmund cắt dây buộc, cất sợi dây để dành, rồi nhấc ra một khối thạch cao vuông, dài hai mươi xentimét, rộng hai mươi xentimét. Kèm theo là một bức thư. Trụ sở chính đã nghe nói đến con dấu mới, *Hai độ dốc biết hết mọi thứ*, và lấy làm mừng vì chi nhánh Đỉnh Núi cuối cùng cũng tìm ra được một định luật. Để bày tủ kính, họ gửi tặng một mô hình tuân theo định luật ấy, có cả giấy chứng nhận. Giấy ghi: tại điểm giữa của mô hình, độ dốc về đông bằng $0$, độ dốc về bắc bằng $0$.

Alice và Oliver cùng cúi xuống xem. Nếu hai độ dốc đã biết hết mọi thứ thì tại điểm giữa, đi hướng nào độ dốc cũng phải bằng $0$. Muốn đặt chén trà thì còn chỗ nào tốt hơn?

Để tỏ lòng kính trọng trụ sở chính, ông Edmund rót trà đường vào một cái đê khâu rồi đặt lên đúng điểm giữa. Cái đê lắc lư, đổ nghiêng, và trà chảy tuột về phía đông nam. Chỗ ấy bằng phẳng theo cả hai hướng, vậy trà chảy đi đằng nào được?

## Dưới cái đê có gì

Nãy giờ chưa ai ngó mô hình từ bên hông. Bây giờ họ mới ngó.

![Hình 1. Mô hình thứ nhất trong không gian và trên bản đồ. O là điểm giữa. Về đông và về bắc, thạch cao ở độ cao 0. Xen vào giữa là một sống núi cao 5 cm, còn về đông nam và tây bắc là rãnh sâu −5 cm. Trên bản đồ, các đường mức là những tia.](figs/01-vi.svg)

Điểm giữa ở độ cao $0$. Từ đó, một sống núi thẳng tắp chạy về đông bắc, một sống nữa chạy về tây nam, cả hai đều cao năm xentimét. Về đông nam và tây bắc thì có hai cái rãnh cũng sâu chừng ấy. Lúc nãy vành cái đê gác lên đầu mút của hai sống núi, bên dưới là hố.

Sau lưng tờ chứng nhận có ghi quy tắc của mô hình. Một đơn vị là mười xentimét, trên bản đồ cũng thế mà chiều cao cũng thế:

$$z=\frac{xy}{x^2+y^2}\ \text{ khi }(x;y)\ne(0;0),\qquad z=0\ \text{ tại }(0;0)$$

Oliver cầm thước đi một lượt. Về đông thì $y$ bằng $0$, tử số bằng $0$, nên suốt đường đi độ cao bằng $0$. Về bắc thì $x$ bằng $0$, và cũng y như vậy. Trên đường về đông bắc, $x$ và $y$ cùng là một số $t$. Khi đó độ cao là $\dfrac{t^2}{2t^2}=\dfrac12$, $t$ là bao nhiêu cũng mặc, mà nửa đơn vị là năm xentimét. Về đông nam, một trong hai số mang dấu ngược lại, và độ cao là $-\frac12$.

| Mỗi biến thay đổi chừng này | Về đông | Về bắc | Về đông bắc | Về đông nam |
|---|---:|---:|---:|---:|
| 10 cm | 0 | 0 | 5 cm | −5 cm |
| 1 cm | 0 | 0 | 5 cm | −5 cm |
| 1 mm | 0 | 0 | 5 cm | −5 cm |

Về đông thì chỉ $x$ thay đổi, về bắc thì chỉ $y$. Về đông bắc thì cả hai cùng thay đổi: "1 cm" nghĩa là sang đông một xentimét và lên bắc một xentimét. Ba hàng giống hệt nhau. Đến gần điểm giữa, sống núi chẳng hề thấp xuống. Cho đến tận hạt thạch cao cuối cùng vẫn là năm xentimét, và sau hạt ấy thì hụt chân.

![Hình 2. Bốn nhát cắt qua điểm giữa của mô hình thứ nhất. Hai nhát về đông và về bắc bằng phẳng. Trên hai đường chéo, độ cao nhảy một cái tại O: ở đó chỉ có đúng một điểm nằm ở độ cao 0.](figs/02-vi.svg)

## Tờ chứng nhận nói đúng

Trụ sở chính chẳng sai chỗ nào. Trên nhát cắt về đông, thạch cao bằng phẳng, nên tại điểm giữa đạo hàm riêng theo $x$ bằng $0$. Trên nhát cắt về bắc cũng vậy. Cả hai con số trong giấy đều đúng. Có điều người ta tìm ra chúng trên hai đường mảnh, còn cả khối thạch cao còn lại thì chúng không nói gì.

Vậy độ dốc về đông bắc là bao nhiêu? Như trong 4.1, ta chia phần lên cao cho quãng đường rồi cho quãng đường ngắn dần. Ở đây quãng đường được đo dọc theo chính nhát cắt. Ngắn đến mấy thì tính từ O vẫn lên năm xentimét.

| Quãng đường trên đường chéo | Phần lên cao | Phần lên cao : quãng đường |
|---:|---:|---:|
| 1 cm | 5 cm | 5 |
| 5 mm | 5 cm | 10 |
| 1 mm | 5 cm | 50 |

Cột cuối cứ lớn mãi. Theo hướng này, mô hình không có độ dốc tại O, vì ở đó có một bước nhảy. Trên mọi đường thẳng khác nằm xen giữa hai trục, chuyện cũng y như vậy, vì độ cao ở đó luôn là một số cố định khác $0$. Nói như ở Chương 2, độ cao **không liên tục** tại điểm giữa: lại gần O đến mấy, ta vẫn có thể đứng cao hơn O năm xentimét. Với đường cong trong N1, chuyện ấy không thể xảy ra, vì chỗ nào đường cong có độ dốc thì chỗ ấy không có bước nhảy. Ở đây có hẳn hai độ dốc, mà bước nhảy vẫn nằm đó.

![Hình 3. Con dốc từ O lên sống núi, với ba quãng đường khác nhau. Lần nào cũng lên 5 cm, nhưng hình đã vẽ thấp bớt cho vừa trang giấy. Con dốc cứ đứng dần, và độ dốc không dừng lại ở con số nào.](figs/03-vi.svg)

"Con dấu cần thêm vài hướng nữa," ông Edmund nói.

## Mô hình đã cải tiến

Dưới lớp rơm còn một mô hình thứ hai, đề chữ ĐÃ CẢI TIẾN. Hình như trụ sở chính đã tự nghĩ ra lời phàn nàn ấy từ trước. Lần này giấy chứng nhận ghi: *Tại điểm giữa, mô hình có độ dốc theo mọi đường thẳng.* Ông Edmund tự hỏi họ thử bằng cách nào. Qua một điểm có vô số đường thẳng, mà trụ sở chính thì cái gì cũng thử hai lần.

Nhưng trên giấy, chỉ cần một phép tính cho tất cả các đường. Quy tắc của mô hình thứ hai là

$$z=\frac{x^2y}{x^4+y^2}\ \text{ khi }(x;y)\ne(0;0),\qquad z=0\ \text{ tại }(0;0)$$

Về đông và về bắc, tử số lại bằng $0$, nên hai độ dốc này bằng $0$. Trên đường chéo, ta thay cả $x$ lẫn $y$ bằng $t$. Độ cao là $\dfrac{t^3}{t^4+t^2}$, chia cả tử lẫn mẫu cho $t^2$ thì còn $\dfrac{t}{t^2+1}$. Với $t=0{,}1$, số này khoảng $0{,}099$, với $t=0{,}01$ thì khoảng $0{,}01$. Vậy độ cao hạ dần về $0$, trên đường này không có bước nhảy. Chia tiếp cho $t$, ta được $\dfrac1{t^2+1}$, và số này tiến về $1$. Cứ mỗi bước $(1;1)$, mặt thạch cao lên $1$.

Với một bước $(u_1;u_2)$ theo hướng bất kỳ mà $u_2$ khác $0$, cách làm vẫn thế. Đi $t$ lần bước ấy thì $x$ là $tu_1$, $y$ là $tu_2$. Ta thay vào quy tắc, chia cả tử lẫn mẫu cho $t^2$, rồi lấy độ cao chia cho $t$:

$$\begin{gathered}
\text{độ cao}=\frac{t^3u_1^2u_2}{t^4u_1^4+t^2u_2^2}=\frac{t\,u_1^2u_2}{t^2u_1^4+u_2^2}\\
\frac{\text{độ cao}}t=\frac{u_1^2u_2}{t^2u_1^4+u_2^2}\ \longrightarrow\ \frac{u_1^2u_2}{u_2^2}=\frac{u_1^2}{u_2}
\end{gathered}$$

Vậy tờ chứng nhận thứ hai cũng đúng, đúng cho mọi đường thẳng.

Thế rồi có một cô kiến đánh hơi thấy trà đường. Cô bò từ mép mô hình lên, và vì không mang thước nên cô không đi thẳng. Cô đi theo một sống núi uốn cong như cánh cung, trên đường $y=x^2$. Ở đó độ cao là

$$\frac{x^2\cdot x^2}{x^4+(x^2)^2}=\frac{x^4}{2x^4}=\frac12$$

Suốt dọc đường, cô kiến ở trên cao năm xentimét. Đến khi chỉ còn cách điểm giữa một hạt thạch cao, cô vẫn ở trên cao năm xentimét. Cô bước nốt bước cuối, rơi xuống đúng năm xentimét. Thế là cô tìm ra điều mà trụ sở chính bỏ sót trên tất cả các đường thẳng của mình.

![Hình 4. Mô hình thứ hai và bản đồ của nó. Trên bản đồ, đường màu cam là sống núi y = x², đường màu xanh là rãnh y = −x². Đường mức 0 là hai trục. Mọi đường mức khác đều là parabol, và đường nào cũng chạy vào O.](figs/04-vi.svg)

::: {.verse}
**Kiến và các chuyên gia**

| Các ông mang thước thẳng
| Đo chéo rồi đo ngang,
| Chiều nào cũng xuống dần
| Về số 0 nhẹ nhàng.
|
| Sống núi uốn vòng cung,
| Kiến chẳng cần thước nào.
| Còn một hạt là tới,
| Hụt chân, ngã lộn nhào.
:::

## Vì sao không đường thẳng nào hay biết

Vô số đường thẳng như thế, chẳng lẽ không có đường nào báo trước? Hãy lấy đường $y=mx$, cứ sang đông một bước thì lên bắc $m$ bước. Đường này gặp sống núi ở chỗ $mx=x^2$, tức là tại O và tại $x=m$, ngoài ra không còn chỗ nào. Nó cắt ngang sống núi đúng một lần, ở độ cao trọn vẹn $\frac12$. Từ đó vào đến O, mặt thạch cao dọc theo đường thẳng cứ thấp dần, xuống đến $0$.

Đường có $m=1$ cắt sống núi tại $x=1$, đường có $m=0{,}3$ cắt tại $x=0{,}3$, đường có $m=0{,}1$ cắt tại $x=0{,}1$. Vậy gần O, đường nào cũng có một đoạn yên ổn, chưa tới sống núi. Nhưng đường càng ngả về nằm ngang thì đoạn ấy càng ngắn. Giả sử có người nói: "Cách O dưới $0{,}05$ thì đường nào cũng thấp." Đường có $m=0{,}01$ cãi lại được ngay, vì tại $x=0{,}01$ nó ở độ cao 5 cm. Chọn khoảng cách nào khác, nhỏ đến mấy, chuyện cũng y như vậy.

![Hình 5. Bên trái: ba đường thẳng và sống núi. Ngoài O, mỗi đường chỉ gặp sống núi một lần. Bên phải: độ cao trên ba đường ấy. Đường nào cũng hạ về 0. Dấu chấm là chỗ đường ấy cao 5 cm, và đường càng ngả về nằm ngang thì chỗ ấy càng gần O.](figs/05-vi.svg)

Mỗi đường thẳng hứa một câu, "gần O thì tôi thấp", và đường nào cũng giữ lời. Chỉ có điều mỗi đường hiểu chữ "gần" theo một kiểu.

Còn một chuyện nữa. Từ nhát cắt thứ ba trong 4.1, Oliver đã tìm ra một định luật: sang đông bao nhiêu thì nhân độ dốc về đông với bấy nhiêu, lên bắc bao nhiêu thì nhân độ dốc về bắc với bấy nhiêu, rồi cộng lại. Cậu đem thử trên mô hình cải tiến.

| Bước | Theo định luật | Nhát cắt cho thấy |
|---|---:|---:|
| (1; 0), về đông | 0 | 0 |
| (0; 1), về bắc | 0 | 0 |
| (1; 1) | 0 + 0 = 0 | 1 |
| (1; 2) | 0 + 2 · 0 = 0 | 1/2 |

Với nhát cắt thứ ba của ngọn núi thì định luật đúng, ở đây thì sai. Vậy không phải cứ có độ dốc là định luật dùng được. Có một thứ gì đó giữ cho các độ dốc của ngọn núi ăn khớp với nhau, mà ở đây lại thiếu.

| Tại điểm giữa | Mô hình thứ nhất | Mô hình thứ hai |
|---|---|---|
| Độ dốc về đông và về bắc | có, 0 và 0 | có, 0 và 0 |
| Độ dốc theo mọi đường thẳng | không có | có |
| Các độ dốc cộng theo định luật | không có độ dốc để so | không |
| Liên tục | không | không |

## Con đường đã đi

![Hình 6. Lần thử sau xét nhiều lối đi hơn lần thử trước. Con kiến lại đến bằng một lối chưa ai thử.](figs/06-vi.svg)

Ông Edmund viết thư cho trụ sở chính, gửi kèm cái đê làm tang vật. Câu trả lời đến trên một tấm bưu thiếp: *Đề nghị quý chi nhánh không cho kiến lên mô hình.*

Ông thở dài, cầm con dấu *Hai độ dốc biết hết mọi thứ* và lấy sợi dây cắt thạch cao gạch ngang một đường. Hỏi mặt đất từng đường một thì không xong, vì đường nào chỉ trả lời cho đường ấy. Phải đặt lên đó một vật gì thử được mọi lối đi cùng một lúc, lối thẳng cũng như lối cong, với cùng một chữ "gần" cho tất cả.

Ông nhìn quanh cửa hàng. Sau cánh cửa có dựng một chồng ván. Nếu đặt một tấm ván lên sườn dốc thì sao nhỉ?

## Bí mật toán học

> Cho $f(x;y)=\dfrac{xy}{x^2+y^2}$ khi $(x;y)\ne(0;0)$, và $f(0;0)=0$. Tại $(0;0)$, hai đạo hàm riêng đều tồn tại và bằng $0$. Nhưng $f(t;t)=\frac12$ với mọi $t\ne0$, nên $f$ không liên tục tại $(0;0)$. Đạo hàm theo hướng của $f$ tại $(0;0)$ chỉ tồn tại dọc theo hai trục.
>
> Cho $g(x;y)=\dfrac{x^2y}{x^4+y^2}$ khi $(x;y)\ne(0;0)$, và $g(0;0)=0$. Với mỗi bước $\mathbf u=(u_1;u_2)$,
>
> $$\lim_{t\to0}\frac{g(t\mathbf u)}{t}=\frac{u_1^2}{u_2}\ \text{ khi }u_2\ne0,\qquad 0\ \text{ khi }u_2=0$$
>
> Vậy tại $(0;0)$, $g$ có độ dốc theo mọi đường thẳng. Nhưng $g(x;x^2)=\frac12$ với mọi $x\ne0$, nên $g$ cũng không liên tục tại $(0;0)$.
>
> **Có các đạo hàm riêng tại một điểm, thậm chí có độ dốc theo mọi đường thẳng qua điểm ấy, vẫn chưa suy ra hàm số liên tục tại đó. Và các độ dốc không nhất thiết cộng được với nhau.**

Cách đọc các ký hiệu: $(x;y)\ne(0;0)$ nghĩa là ít nhất một trong hai số khác $0$, tức là ta không đứng ở điểm giữa. $g(t\mathbf u)$ là độ cao sau khi đi $t$ lần bước $\mathbf u$ từ điểm giữa. Nếu $\mathbf u$ dài $1$ thì giới hạn này là đạo hàm theo hướng trong 4.1. Nếu bước dài hơn thì đó là phần lên cao cho mỗi bước như vậy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai đạo hàm riêng chưa đủ | Cái đê đổ trên chỗ có giấy chứng nhận bằng phẳng | Đừng vội tin hai nhát cắt |
| Mọi đường thẳng vẫn chưa đủ | Con kiến trên sống núi cong | Nhớ thử cả lối đi cong |
| Đoạn yên ổn | Mỗi đường hiểu chữ "gần" một kiểu | Hiểu vì sao bước nhảy trốn được |
| Độ dốc không cộng được | Có 0 và 0, mà lại ra 1 | Thấy các độ dốc không ăn khớp |

## Thử nghĩ xem

1. Tìm độ cao của mô hình thứ nhất trên đường $y=2x$, với $x\ne0$. Độ cao ấy có phụ thuộc $x$ không?
2. Tại điểm giữa, độ dốc của mô hình thứ hai cho bước $(1;-1)$ là bao nhiêu? Cho bước $(2;1)$ thì sao?
3. Trụ sở chính đề nghị mô hình thứ ba, $z=\sqrt{|xy|}$. Mô hình này không có bước nhảy, và tại điểm giữa, độ dốc về đông và về bắc đều bằng $0$. Gần điểm giữa, trên đường chéo $y=x$, mô hình trông thế nào? Định luật của Oliver có đúng không?

::: {.answers}
**Lời giải.** 1. Độ cao là $\frac{2x^2}{5x^2}=\frac25$ với mọi $x$, tức là $4$ xentimét. 2. Công thức $\frac{u_1^2}{u_2}$ cho $-1$ với bước $(1;-1)$ và $4$ với bước $(2;1)$. 3. Trên đường chéo, độ cao là $\sqrt{t^2}=|t|$. Về đông bắc, mỗi bước $(1;1)$ lên $1$, mà về tây nam cũng lên, nên ở giữa có một chỗ gãy nhọn và không có độ dốc. Định luật đòi số $0$, vậy ở đây định luật cũng sai, dù chẳng có gì nhảy.
:::

## Ghi chú lịch sử

**Cũng mô hình ấy, ở Poitiers.** Năm 1912, Maurice Fréchet, khi đó là giáo sư ở Poitiers, viết một bài báo nhan đề "Về khái niệm vi phân toàn phần". Ông muốn chỉ ra rằng định nghĩa quen dùng thời ấy đòi hỏi quá ít: chỉ cần các đạo hàm riêng tồn tại. Ví dụ của ông chính là mô hình thứ nhất trong truyện này, $\frac{xy}{x^2+y^2}$ với giá trị $0$ tại gốc, và ông nhận xét rằng khi $x=y$ thì giá trị là $\frac12$. Ví dụ thứ hai của ông là $\sqrt{|xy|}$, mô hình trong câu hỏi 3. Hàm số này liên tục, hai đạo hàm riêng tại gốc đều bằng $0$, vậy mà theo nghĩa của ông thì nó không có vi phân tại đó.

*Nguồn: Maurice Fréchet, "Sur la notion de différentielle totale", Nouvelles annales de mathématiques, loạt 4, tập 12 (1912), trang 385 đến 403, Numdam.*
