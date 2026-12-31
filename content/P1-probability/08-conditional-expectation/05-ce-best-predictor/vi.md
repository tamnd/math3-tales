---
title: Người mua trả theo bình phương
form: 2
quote: "Ai đoán dư hay ai đoán thiếu thì, mèo ạ, cũng trả tôi bấy nhiêu thôi."
by: "Người mua đội mũ, nói với con mèo trên bờ tường"
---

Người đội mũ đặt bản giao kèo xuống. Mùa thu tới, ông ta sẽ bốc một trong hai mươi thẻ, và bác làm vườn nói cây ấy mọc trên đất nào. Khi đó chỉ việc dò tấm thẻ dự báo xem nó ghi mấy giỏ. Người mua trả $20$ xu, nhưng trừ đi bình phương của chỗ đoán sai. Thẻ ghi $4$ mà cây cho $6$ thì trừ $4$ xu. Cây cho $9$ thì trừ những $25$, tức là phải bù thêm cho ông năm xu.

Cả khách sạn chỉ được nộp một tấm. Chưa đầy mười lăm phút, trên bờ tường đã bày năm tấm. Oliver ghi ba lần số $4$, vì trung bình của cả vườn là $4$ và cậu nghĩ thế là đủ mệt rồi. Bà bếp cho rằng nên nới tay với đất cát và khen đất thịt thêm một chút. Người mua có sẵn một tấm mang từ thung lũng bên. Bác làm vườn thì tin đất sét của mình khá hơn lời đồn. Còn bà đan giỏ đem ra ba số trung bình của bà.

![Hình 1. Năm tấm thẻ cho một bản giao kèo. Bạn sẽ nộp tấm nào, và liệu có tấm thứ sáu nào hơn không?](figs/01-vi.svg)

Có thể viết ra nhiều tấm thẻ đến mức thử không xuể. Làm sao dám nói rằng không còn tấm nào tốt hơn?

## Từng loại đất một

Như mọi khi, ta tin cuốn sổ của bác làm vườn, và mỗi thẻ gỗ có xác suất $1/20$. Thế thì có thể đem các tấm dự báo ra thử trên những cây của năm ngoái. Alice, cô bé vẫn quen làm từng phần một, bắt đầu với đất thịt, nơi năm cây cho $5$, $6$, $7$, $8$ và $9$ giỏ. Nếu thẻ ghi $8$ thì đoán sai $3$, $2$, $1$, $0$ và $1$ giỏ, các bình phương cộng lại là $9+4+1+0+1=15$, trung bình là $3$. Cô làm y như vậy với các số khác.

| Số đoán cho đất thịt | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|
| Trung bình bình phương chỗ sai | 6 | 3 | 2 | 3 | 6 |

Số nhỏ nhất đứng dưới số $7$, trung bình của đất thịt. Các số khác lớn hơn nó $1$ hoặc $4$, và đó là bình phương khoảng cách tới $7$.

![Hình 2. Trung bình bình phương chỗ sai ứng với mỗi số đoán cho đất thịt. Đoán giỏi nhất vẫn còn phải trả một ít.](figs/02-vi.svg)

Đây chính là phép tính của câu chuyện trước. Từ số đoán $c$ ta đi đến trung bình của loại đất, rồi từ đó đến từng cây. Bình phương lên và cộng qua năm cây thì các tích chéo triệt tiêu. Còn lại

$$\text{trung bình bình phương}=2+(7-c)^2$$

Số $2$ là phương sai bên trong đất thịt. Đoán cách nào cũng không xóa được nó. Phần thứ hai chỉ bằng $0$ khi $c$ là $7$, ngoài ra đều lớn hơn $0$. Một dòng ấy nói về mọi số $c$ cùng một lúc, cả $6{,}9$ lẫn $100$.

Với đất cát thì cũng thế quanh số $2$, với đất sét quanh số $5$. Tấm thẻ có riêng một chỗ ghi cho mỗi loại đất, chỗ này không vướng chỗ kia. Chỗ nào cũng ghi số tốt nhất cho loại đất của mình thì cả tấm là tấm tốt nhất. Đó là tấm của bà đan giỏ.

## Một tấm thẻ sai đắt thêm bao nhiêu

Giờ còn nói được những tấm khác đắt hơn bao nhiêu. Tấm của Oliver trung bình mất $5{,}5$ xu, vì đó là phương sai của cả hai mươi cây. Tấm tốt nhất mất $1$ xu, trung bình của các phương sai bên trong. Chênh nhau $4{,}5$, và số ấy là trung bình bình phương khoảng cách giữa chính hai tấm thẻ: ở đất cát chúng cách nhau $2$, ở đất sét $1$, ở đất thịt $3$, mà $\tfrac12\cdot4+\tfrac14\cdot1+\tfrac14\cdot9=4{,}5$.

| Tấm thẻ | Cách 2, 5, 7 bao xa | Trung bình bình phương khoảng cách | Trung bình bị trừ |
|---|---|---:|---:|
| Oliver: 4, 4, 4 | 2, 1, 3 | 4,5 | 5,5 |
| bà bếp: 3, 5, 8 | 1, 0, 1 | 0,75 | 1,75 |
| người mua: 1, 6, 9 | 1, 1, 2 | 1,75 | 2,75 |
| bác làm vườn: 2, 6, 7 | 0, 1, 0 | 0,25 | 1,25 |
| bà đan giỏ: 2, 5, 7 | 0, 0, 0 | 0 | 1 |

Ở mỗi dòng, số cuối bằng số đứng trước nó cộng thêm $1$. Gọi $g$ là quy tắc của bà đan giỏ, $h$ là một quy tắc khác bất kỳ cũng chỉ nhìn vào loại đất. Khi đó

$$E[(Y-h(X))^2]=E[(Y-g(X))^2]+E[(g(X)-h(X))^2]$$

![Hình 3. Tấm nào cũng trả chung một phần là 1. Phần thêm vào tùy tấm ấy nằm cách tấm tốt nhất bao xa.](figs/03-vi.svg)

Kỳ vọng có điều kiện là phỏng đoán tốt nhất theo đúng nghĩa này. Không quy tắc nào chỉ nhìn vào $X$ mà có trung bình bình phương chỗ sai nhỏ hơn.

## Cái bóng

Một tổng các bình phương, và một dòng không có tích chéo. Alice từng gặp điều này ở tập đại số tuyến tính, trong chuyện ngọn đèn chiếu thẳng xuống mặt bàn (A1, Chương 10 và 11). Ở đó bình phương các cạnh cộng lại được là nhờ một góc vuông. Trong vườn táo thì góc vuông nằm ở đâu?

Hãy lấy một khu vườn nhỏ đến mức vẽ ra được. Hai cây trên đất cát cho $1$ và $3$ giỏ, một cây trên đất sét cho $4$ giỏ. Viết ba số thành một danh sách, $(1;3;4)$. Danh sách ba số là một điểm trong không gian. Tấm thẻ cũng cho một danh sách, nhưng không phải danh sách nào cũng được. Nó không phân biệt nổi hai cây đất cát, nên phải nói hai lần cùng một số, $(a;a;b)$. Tất cả các điểm như thế lấp đầy một mặt phẳng, còn điểm của ba cây nằm ngoài mặt phẳng ấy.

Trung bình bình phương chỗ sai là bình phương khoảng cách giữa hai điểm, chia cho ba. Vậy tấm thẻ tốt nhất là điểm của mặt phẳng nằm gần các cây nhất. Chuyện ngọn đèn đã chỉ cách tìm. Ta đi đến mặt phẳng theo hướng vuông góc và đặt chân đúng chỗ cái bóng, ở trường gọi là hình chiếu vuông góc. Ở đây cái bóng phải là $(2;2;4)$, tức là trung bình của hai loại đất.

![Hình 4. Điểm của ba cây và cái bóng của nó trên mặt phẳng các tấm thẻ. Đoạn màu cam gặp mặt phẳng theo góc vuông.](figs/04-vi.svg)

Góc ấy có vuông thật không? Phần còn lại giữa các cây và cái bóng là $(1;3;4)-(2;2;4)=(-1;1;0)$. Với danh sách, muốn thử góc vuông thì nhân từng chỗ rồi cộng lại. Mặt phẳng có hai hướng $(1;1;0)$ và $(0;0;1)$. Hướng thứ nhất cho $-1+1+0=0$, hướng thứ hai cũng cho $0$. Hóa ra câu "trong mỗi loại đất, các chỗ sai bù trừ nhau" và câu "phần còn lại vuông góc với mặt phẳng" là một. Một tấm thẻ khác, $(1;1;5)$, có bình phương khoảng cách tới các cây là $0+4+1=5$. Đi vòng qua cái bóng thì được $2+3$, đúng như định lý Pythagoras.

Với hai mươi cây thì mọi thứ vẫn thế, chỉ có hình là không vẽ nổi. Cuốn sổ là một danh sách hai mươi chỗ. Các tấm thẻ làm thành một mảnh phẳng có ba hướng tự do, mỗi loại đất một hướng, và bóng của cuốn sổ trên đó là tấm thẻ $2$, $5$, $7$. Kiểu của Oliver, một số cho mọi cây, nằm trên một đường thẳng trong mảnh phẳng ấy, và bóng của cuốn sổ trên đường thẳng là số $4$. Ba điểm đó làm thành một tam giác vuông.

![Hình 5. Định lý Pythagoras trong vườn táo. Số ghi bên các cạnh là trung bình bình phương, cạnh huyền 5,5, hai cạnh góc vuông 4,5 và 1.](figs/05-vi.svg)

Đó là $5{,}5=4{,}5+1$ của câu chuyện trước. Còn nếu chiếu cuốn sổ xuống mảnh phẳng của các tấm thẻ trước, rồi từ đó chiếu tiếp xuống đường thẳng, ta đến đúng số $4$ như khi chiếu một lần. Đó là quy tắc tháp của câu chuyện thứ ba.

Đường hồi quy của Chương 7 cũng có chỗ ở đây. Khi $X$ là một số và chỉ cho phép những quy tắc dạng $a+bX$, ta tìm cái bóng trên một mảnh phẳng nhỏ hơn. Kết quả là đường thẳng tốt nhất. Kỳ vọng có điều kiện là cái bóng trên mảnh lớn, nơi có mọi quy tắc, thẳng hay cong. Nó chỉ có thể gần hơn hoặc gần bằng thế.

## Tốt nhất về mặt nào?

Người mua gật đầu rồi hỏi thêm hai câu. Tấm của bà đan giỏ có lần nào cũng thắng không? Trong riêng một mùa thu thì chưa chắc. Nếu ông bốc trúng cây đất thịt chín giỏ, tấm thẻ ghi số $9$ của ông không sai chút nào. Tấm của bà đan giỏ tốt nhất tính trung bình trên mọi lần bốc.

Thế nếu ông trừ theo độ lớn của chỗ sai chứ không theo bình phương thì sao? Giả sử ba cây trên cùng một loại đất cho $1$, $1$ và $10$ giỏ. Trung bình là $4$, và nó đoán sai tổng cộng $3+3+6=12$ giỏ. Đoán $1$, số đứng giữa trong ba số, thì chỉ sai $0+0+9=9$.

![Hình 6. Ba cây, hai số đoán, hai cách trừ tiền. Cách trừ quyết định số nào tốt hơn.](figs/06-vi.svg)

Vậy chữ "tốt nhất" đi liền với bình phương. Ai trừ theo độ lớn thì nên hỏi số đứng giữa, tức là trung vị. Chọn bình phương thì có lý do, ngoài việc dễ tính: một chỗ sai lớn thường tai hại hơn hai chỗ sai nhỏ nhiều, và với bình phương nó cũng bị trừ nặng hơn nhiều.

Còn một điều nữa mà tấm thẻ của bà đan giỏ không hứa. Ai biết cây cạnh giếng có thể dành cho nó một dòng riêng và bị trừ ít hơn. Chẳng có gì mâu thuẫn cả. Người ấy nhìn thấy nhiều hơn loại đất, và mảnh phẳng của người ấy có thêm một hướng.

Lọc tiếng ồn trong một cuộc gọi là làm việc với cái bóng này. Điện thoại chỉ biết những gì micrô nghe được, giọng nói và tiếng xe cộ trộn vào nhau. Trong mọi quy tắc biến mớ ấy thành giọng nói, nó tìm quy tắc có trung bình bình phương chỗ sai nhỏ nhất, và quy tắc tốt nhất có thể có là một kỳ vọng có điều kiện.

## Con đường đã đi

![Hình 7. Từ năm tấm thẻ trên bờ tường đến một góc vuông.](figs/07-vi.svg)

::: {.verse}
**Cái bóng**

| Sổ kia một điểm trên cao,
| Bao nhiêu tấm thẻ, tấm nào với lên?
| Thẻ nằm phẳng lặng một bên,
| Ngọn đèn rọi thẳng từ trên xuống nền.
|
| Bóng kia rơi xuống, nằm yên,
| Ấy là tấm thẻ ít tiền phải chi.
|
| Thẻ kia đến sổ mà đi,
| Đường ngang tới bóng, tức thì rẽ lên.
| Quãng lên ai cũng phải đền,
| Quãng ngang dài ngắn là tiền trả thêm.
:::

Người mua ký nhận tấm thẻ của bà đan giỏ. Lúc ra về, ông ta uống một gáo nước ở cái thùng hứng nước mưa sau nhà kho rồi ngó vào thùng. Thùng cao bằng Alice, và chỉ nửa trên có ô kính nhìn vào. "Hôm nay tôi thấy được mặt nước", ông nói, "còn có hôm tôi chỉ thấy là mình không thấy. Lúc ấy tấm thẻ của bà nói sao?" Ở đây chẳng có loại đất nào để kê thành dòng, mà cắt một lát thì xem ra cũng không hợp.

## Bí mật toán học

> **Dự báo tốt nhất.** Giả sử $E[Y^2]<\infty$ và $g(X)=E[Y\mid X]$. Với mọi quy tắc $h$ có $E[h(X)^2]<\infty$,
> $$E[(Y-h(X))^2]=E[(Y-g(X))^2]+E[(g(X)-h(X))^2]$$
> Do đó $g(X)$ có trung bình bình phương chỗ sai nhỏ nhất, và quy tắc nào đạt cùng mức ấy thì trùng với nó với xác suất $1$.
>
> **Góc vuông.** Với mọi quy tắc $h$ như trên
> $$E[(Y-g(X))\,h(X)]=0$$

Ở đây $E[UV]$ đóng vai mà tích của hai danh sách đã đóng với các cây. Hai biến ngẫu nhiên vuông góc với nhau nếu $E[UV]=0$, còn $E[U^2]$ là bình phương của độ dài. Dòng thứ hai suy từ câu chuyện thứ ba. Khi đã biết $X$ thì $h(X)$ là một số cố định, được đưa ra ngoài, còn trung bình của $Y-g(X)$ bằng $0$. Dòng thứ nhất là bình phương của $(Y-g(X))+(g(X)-h(X))$. Trong tích chéo của nó có quy tắc $g-h$, nên theo dòng thứ hai tích chéo bằng $0$. Không bước nào cần đến bảng. Với mật độ thì công thức vẫn đúng, dù ở đó một không gian có hữu hạn hướng không còn đủ chỗ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bình phương chỗ sai | 20 xu trừ đi bình phương | Để hỏi "tốt nhất" mà trả lời được |
| Một loại đất | Đường cong có đáy ở số 7 | Trung bình là số đoán tốt nhất |
| Phần đắt thêm | 1, cộng khoảng cách giữa hai tấm thẻ | Biết một quy tắc sai tốn thêm bao nhiêu |
| Cái bóng | Ngọn đèn trên mặt phẳng các tấm thẻ | Phỏng đoán tốt nhất là điểm gần nhất |
| Góc vuông | Phần còn lại $(-1;1;0)$ | Cách thử xem một phỏng đoán đã tốt nhất chưa |
| Cách trừ khác | 1, 1 và 10 | Tính theo độ lớn thì trung vị thắng |

## Thử nghĩ xem

1. Ba cây trên cùng một loại đất cho $2$, $4$ và $9$ giỏ. Tính theo bình phương thì nên đoán số nào, và trung bình bình phương chỗ sai là bao nhiêu? Còn nếu đoán $6$ thì sao? Hãy dùng kết quả đầu.
2. Trong khu vườn nhỏ với danh sách $(1;3;4)$, có người quên mất các loại đất và chỉ cho phép những tấm thẻ $(a;a;a)$. Bây giờ cái bóng nằm ở đâu? Hãy thử góc vuông.
3. Một người dự báo biết nhiệt độ hôm nay và đoán nhiệt độ ngày mai bằng quy tắc tốt nhất. Người hàng xóm biết nhiệt độ hôm nay và cả gió hôm nay. Quy tắc tốt nhất của người hàng xóm có thể kém hơn không?

::: {.answers}
**Lời giải.** 1. Trung bình là $5$, các bình phương $9$, $1$ và $16$ có trung bình $26/3\approx8{,}67$. Số $6$ cách trung bình $1$, nên trung bình bình phương của nó là $26/3+1=29/3\approx9{,}67$. 2. Cái bóng là trung bình của tất cả, mỗi chỗ đều là $8/3$. Phần còn lại là $(-\tfrac53;\tfrac13;\tfrac43)$, nhân với hướng $(1;1;1)$ được $-\tfrac53+\tfrac13+\tfrac43=0$. 3. Không, nếu đo bằng trung bình bình phương. Người hàng xóm có quyền lờ gió đi, nên quy tắc nào của người kia cũng là một quy tắc của mình. Còn trong một ngày riêng lẻ, người hàng xóm vẫn có thể đoán sai nhiều hơn.
:::

## Ghi chú lịch sử

**Một quy tắc sửa phỏng đoán.** Năm 1945, nhà toán học trẻ David Blackwell nghe nhà thống kê Abe Girshick nói chuyện về những phép kiểm tra có thể dừng sớm, và từ đó ông không rời được thống kê nữa. Hai năm sau ông in một bài báo có cụm từ "Conditional Expectation" (kỳ vọng có điều kiện) ngay trong tên. Một ý trong bài làm việc giống như bác làm vườn san đều các giỏ. Nếu có một phỏng đoán bị những chuyện tình cờ không quan trọng chi phối, ta thay nó bằng kỳ vọng có điều kiện của nó, khi biết phần dữ liệu đáng kể. Trung bình bình phương sai số không lớn lên. C. R. Rao cũng đi đến ý này trong một bài báo năm 1945, và tên Kolmogorov cũng được nhắc cùng. Nhiều giáo trình gọi đó là định lý Rao-Blackwell.

*Nguồn: MacTutor History of Mathematics Archive, "David Blackwell"; D. Blackwell, "Conditional Expectation and Unbiased Sequential Estimation", Annals of Mathematical Statistics 18 (1947); Encyclopedia of Mathematics, "Rao-Blackwell-Kolmogorov theorem".*
