---
title: Người mua trả theo bình phương
form: 2
quote: "Mèo ạ, đoán dư hay đoán thiếu thì cũng phải trả tôi bấy nhiêu thôi."
by: "Người mua đội mũ, nói với con mèo trên bờ tường"
---

Người đội mũ đặt bản giao kèo xuống. Mùa thu tới, ông ta sẽ bốc một trong hai mươi thẻ, và bác làm vườn nói cây ấy mọc trên đất nào. Khi đó chỉ việc dò tấm thẻ dự báo xem nó ghi mấy giỏ. Người mua trả $20$ xu, nhưng trừ đi bình phương của sai số. Thẻ ghi $4$ mà cây cho $6$ thì trừ $4$ xu. Cây cho $9$ thì trừ những $25$, tức là phải bù thêm cho ông năm xu.

Cả khách sạn chỉ được nộp một tấm. Chưa đầy mười lăm phút, trên bờ tường đã bày năm tấm. Oliver ghi ba lần số $4$, vì trung bình của cả vườn là $4$ và cậu nghĩ thế là đủ mệt rồi. Bà bếp cho rằng nên nới tay với đất cát và khen đất thịt thêm một chút. Người mua có sẵn một tấm mang từ thung lũng bên. Bác làm vườn thì tin đất sét của mình khá hơn lời đồn. Còn bà đan giỏ đem ra ba số trung bình của bà.

![Hình 1. Năm tấm thẻ cho một bản giao kèo. Bạn sẽ nộp tấm nào, và liệu có tấm thứ sáu nào hơn không?](figs/01-vi.svg)

Có thể viết ra nhiều tấm thẻ đến mức thử không xuể. Làm sao dám nói rằng không còn tấm nào tốt hơn?

## Từng loại đất một

Như mọi khi, ta tin cuốn sổ của bác làm vườn, và mỗi thẻ gỗ có xác suất $1/20$. Thế thì có thể đem các tấm dự báo ra thử trên những cây của năm ngoái. Alice bắt đầu với đất thịt, nơi năm cây cho $5$, $6$, $7$, $8$ và $9$ giỏ. Nếu thẻ ghi $8$ thì các sai số là $3$, $2$, $1$, $0$ và $1$ giỏ, bình phương lên rồi cộng lại là $9+4+1+0+1=15$, trung bình là $3$. Số $3$ này gọi là sai số bình phương trung bình của số đoán $8$. Cô làm y như vậy với các số khác.

| Số đoán cho đất thịt | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|
| Sai số bình phương trung bình | 6 | 3 | 2 | 3 | 6 |

Số nhỏ nhất đứng dưới số $7$, trung bình của đất thịt. Các số khác lớn hơn nó $1$ hoặc $4$, và đó là bình phương khoảng cách tới $7$.

![Hình 2. Sai số bình phương trung bình của mỗi số đoán cho đất thịt. Đoán giỏi nhất vẫn còn phải trả một ít.](figs/02-vi.svg)

Đây chính là phép tính của câu chuyện trước. Từ số đoán $c$ ta đi đến trung bình của loại đất, rồi từ đó đến từng cây. Bình phương lên và cộng qua năm cây thì các tích chéo triệt tiêu. Còn lại

$$\text{sai số bình phương trung bình}=2+(7-c)^2$$

Số $2$ là phương sai trong nhóm đất thịt. Đoán cách nào cũng không xóa được nó. Phần thứ hai chỉ bằng $0$ khi $c$ là $7$, ngoài ra đều lớn hơn $0$. Một dòng ấy nói về mọi số $c$ cùng một lúc, cả $6{,}9$ lẫn $100$.

Với đất cát thì cũng thế quanh số $2$, với đất sét quanh số $5$. Tấm thẻ có riêng một chỗ ghi cho mỗi loại đất, chỗ này không vướng chỗ kia. Chỗ nào cũng ghi số tốt nhất cho loại đất của mình thì cả tấm là tấm tốt nhất. Đó là tấm của bà đan giỏ.

## Một tấm thẻ sai đắt thêm bao nhiêu

Giờ còn nói được những tấm khác đắt hơn bao nhiêu. Tấm của Oliver trung bình mất $5{,}5$ xu, vì đó là phương sai của cả hai mươi cây. Tấm tốt nhất mất $1$ xu, trung bình của các phương sai trong từng nhóm. Chênh nhau $4{,}5$, và số ấy là trung bình bình phương khoảng cách giữa chính hai tấm thẻ: ở đất cát chúng cách nhau $2$, ở đất sét $1$, ở đất thịt $3$, mà $\tfrac12\cdot4+\tfrac14\cdot1+\tfrac14\cdot9=4{,}5$.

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

Kỳ vọng có điều kiện là phỏng đoán tốt nhất theo đúng nghĩa này. Không quy tắc nào chỉ nhìn vào $X$ mà có sai số bình phương trung bình nhỏ hơn.

## Cái bóng

Một tổng các bình phương, và một dòng không có tích chéo. Alice đã quen với điều này từ các tam giác. Bình phương hai cạnh ngắn cộng lại thành bình phương cạnh dài, và được thế là nhờ một góc vuông. Trong vườn táo thì góc vuông nằm ở đâu?

Hãy lấy một khu vườn nhỏ đến mức vẽ ra được. Hai cây trên đất cát cho $1$ và $3$ giỏ, một cây trên đất sét cho $4$ giỏ. Viết ba số thành một danh sách, $(1;3;4)$. Danh sách ba số là một điểm trong không gian. Tấm thẻ cũng cho một danh sách, nhưng không phải danh sách nào cũng được. Nó không phân biệt nổi hai cây đất cát, nên phải nói hai lần cùng một số, $(a;a;b)$. Tất cả các điểm như thế lấp đầy một mặt phẳng, còn điểm của ba cây nằm ngoài mặt phẳng ấy.

Sai số bình phương trung bình là bình phương khoảng cách giữa hai điểm, chia cho ba. Vậy tấm thẻ tốt nhất là điểm của mặt phẳng nằm gần các cây nhất. Hãy coi mặt phẳng là sàn nhà, có ngọn đèn rọi thẳng xuống. Điểm của các cây lơ lửng trên không, còn bóng của nó nằm trên sàn, ngay phía dưới. Từ một tấm thẻ bất kỳ khác, ta có thể đi dọc sàn đến cái bóng rồi leo thẳng lên. Hai đoạn ấy gặp nhau theo góc vuông, nên đường đi thẳng là cạnh huyền của một tam giác vuông, và nó dài hơn riêng đoạn leo. Điểm gần nhất chính là cái bóng, ở trường gọi là hình chiếu vuông góc. Ở đây cái bóng phải là $(2;2;4)$, tức là trung bình của hai loại đất.

![Hình 4. Mặt phẳng các tấm thẻ, vẽ như một mặt sàn. Mỗi giao điểm là một tấm thẻ ghi số nguyên. Bên ba đoạn đường là bình phương độ dài của chúng.](figs/04-vi.svg)

Các con số có đồng ý không? Lấy một tấm thẻ khác, $(1;1;5)$. Bình phương khoảng cách từ nó tới các cây là $0+4+1=5$. Từ cái bóng tới các cây là $1+1+0=2$, từ tấm thẻ tới cái bóng là $1+1+1=3$. Quả nhiên $5=2+3$, đúng như định lý Pythagoras.

Không phải riêng tấm thẻ này gặp may. Đoạn leo là $(1;3;4)-(2;2;4)=(-1;1;0)$, tức là các sai số của ba cây. Còn một đoạn đi dọc sàn bao giờ cũng có dạng $(s;s;t)$, vì hai cây đất cát luôn nhận cùng một số. Cộng hai đoạn lại rồi bình phương lên thì các tích chéo là $-s+s+0=0$. Hóa ra câu "trong mỗi loại đất, các sai số bù trừ nhau" và câu "đoạn leo vuông góc với mặt sàn" là một.

Với hai mươi cây thì không ai vẽ nổi nữa, nhưng tính vẫn thế. Cuốn sổ là một danh sách hai mươi chỗ. Các tấm thẻ cũng là danh sách như vậy, nhưng chỉ có ba số được chọn tự do, mỗi loại đất một số. Chúng làm thành một không gian ba chiều, và bóng của cuốn sổ trên đó là tấm thẻ $2$, $5$, $7$.

Oliver chỉ được chọn một số, dùng chung cho mọi cây. Trong những tấm kiểu ấy, tấm gần nhất là $4$, $4$, $4$. Cuốn sổ, tấm thẻ của bà đan giỏ và tấm thẻ của Oliver là ba đỉnh của một tam giác vuông.

![Hình 5. Định lý Pythagoras trong vườn táo. Số ghi bên các cạnh là trung bình bình phương, cạnh huyền 5,5, hai cạnh góc vuông 4,5 và 1.](figs/05-vi.svg)

Đó là $5{,}5=4{,}5+1$ của câu chuyện trước. Còn nếu chiếu cuốn sổ lên các tấm thẻ nói chung trước, rồi từ đó chiếu tiếp lên những tấm kiểu Oliver, ta đến đúng số $4$ như khi chiếu một lần. Đó là quy tắc tháp của câu chuyện thứ ba.

Đường thẳng mà Chương 7 kẻ qua một đám điểm cũng có chỗ ở đây. Khi $X$ là một số và chỉ cho phép những quy tắc dạng $a+bX$, quy tắc gần nhất chính là đường ấy. Kỳ vọng có điều kiện là quy tắc gần nhất trong mọi quy tắc, thẳng hay cong. Vì vậy nó gần hơn đường thẳng, cùng lắm là cách đúng bằng thế.

## Tốt nhất về mặt nào?

Người mua gật đầu rồi hỏi thêm hai câu. Tấm của bà đan giỏ có lần nào cũng thắng không? Trong riêng một mùa thu thì chưa chắc. Nếu ông bốc trúng cây đất thịt chín giỏ, tấm thẻ ghi số $9$ của ông không sai chút nào. Tấm của bà đan giỏ tốt nhất khi xét trung bình trên mọi lần bốc.

Thế nếu ông trừ theo độ lớn của sai số chứ không theo bình phương thì sao? Giả sử ba cây trên cùng một loại đất cho $1$, $1$ và $10$ giỏ. Trung bình là $4$, bình phương các sai số của nó cộng lại được $9+9+36=54$. Đoán $1$, số đứng giữa trong ba số, thì được $0+0+81=81$. Tính theo bình phương thì số $4$ hơn. Nhưng nếu cộng độ lớn của các sai số thì số $4$ mất $3+3+6=12$, còn số $1$ chỉ mất $0+0+9=9$.

![Hình 6. Ba cây, hai số đoán, hai cách trừ tiền. Cách trừ quyết định số nào tốt hơn.](figs/06-vi.svg)

Vậy chữ "tốt nhất" đi liền với bình phương. Ai trừ theo độ lớn thì nên hỏi số đứng giữa, tức là trung vị. Nhích số đoán từ chỗ giữa lên cao thì nó gần thêm các cây phía trên, nhưng lại xa ra ít nhất bấy nhiêu cây khác. Còn người mua chọn bình phương là có lý do. Mười lần sai một giỏ chỉ làm ông trừ $10$ xu, chuyện ấy ông chịu được. Một lần sai mười giỏ thì trừ tới $100$, vì hôm đó xe của ông phải về không.

Còn một điều nữa mà tấm thẻ của bà đan giỏ không hứa. Ai biết cây cạnh giếng có thể dành cho cây ấy một dòng riêng và bị trừ ít hơn. Người ấy nhìn thấy nhiều hơn loại đất, và có thêm một số được chọn tự do.

Chiếc điện thoại lọc tiếng ồn trong cuộc gọi cũng đi tìm cái bóng này. Nó chỉ biết những gì micrô nghe được, giọng nói và tiếng xe cộ trộn vào nhau. Trong mọi quy tắc biến mớ ấy thành giọng nói, quy tắc có sai số bình phương trung bình nhỏ nhất là một kỳ vọng có điều kiện. Điện thoại thật chỉ đến gần được quy tắc ấy thôi.

## Con đường đã đi

![Hình 7. Từ năm tấm thẻ trên bờ tường đến một góc vuông.](figs/07-vi.svg)

::: {.verse}
**Cái bóng**

| Cả vườn một điểm trên cao,
| Nhìn quanh chẳng tấm thẻ nào với lên.
| Thẻ nằm trải phẳng một bên,
| Ngọn đèn rọi thẳng từ trên xuống nền.
|
| Bóng rơi vào tấm đỡ tiền,
| Chỉ còn một quãng leo lên phải đền.
| Tấm xa trả nó trước tiên,
| Rồi bình phương quãng nằm trên mặt sàn.
:::

Người mua ký nhận tấm thẻ của bà đan giỏ. Lúc ra về, ông ta ghé uống nước ở vòi thùng nước mưa sau nhà kho. Thùng đậy nắp, và chỉ nửa trên có ô kính nhìn vào. "Hôm nay tôi thấy được mặt nước", ông nói, "còn có hôm tôi chỉ thấy là mình không thấy. Lúc ấy tấm thẻ của bà nói sao?" Ở đây chẳng có loại đất nào để kê thành dòng, mà cắt một lát thì xem ra cũng không hợp.

## Bí mật toán học

> **Dự báo tốt nhất.** Giả sử $E[Y^2]<\infty$ và $g(X)=E[Y\mid X]$. Với mọi quy tắc $h$ có $E[h(X)^2]<\infty$,
> $$E[(Y-h(X))^2]=E[(Y-g(X))^2]+E[(g(X)-h(X))^2]$$
> Do đó $g(X)$ có sai số bình phương trung bình nhỏ nhất, và quy tắc nào đạt cùng mức ấy thì trùng với nó với xác suất $1$.
>
> **Góc vuông.** Với mọi quy tắc $h$ như trên
> $$E[(Y-g(X))\,h(X)]=0$$

Ở đây $E[UV]$ đóng vai mà tích của hai danh sách đã đóng với các cây. Hai biến ngẫu nhiên vuông góc với nhau nếu $E[UV]=0$, còn $E[U^2]$ là bình phương của độ dài. Dòng thứ hai suy từ câu chuyện thứ ba. Khi đã biết $X$ thì $h(X)$ là một số cố định, được đưa ra ngoài, còn trung bình của $Y-g(X)$ bằng $0$. Dòng thứ nhất là bình phương của $(Y-g(X))+(g(X)-h(X))$. Trong tích chéo của nó có quy tắc $g-h$, nên theo dòng thứ hai tích chéo bằng $0$. Không bước nào cần đến bảng. Với mật độ thì công thức vẫn đúng, dù khi ấy phải dùng không gian vô hạn chiều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bình phương sai số | 20 xu trừ đi bình phương | Để hỏi "tốt nhất" mà trả lời được |
| Một loại đất | Đường cong có đáy ở số 7 | Trung bình là số đoán tốt nhất |
| Phần đắt thêm | 1, cộng khoảng cách giữa hai tấm thẻ | Biết một quy tắc sai tốn thêm bao nhiêu |
| Cái bóng | Ngọn đèn trên mặt phẳng các tấm thẻ | Phỏng đoán tốt nhất là điểm gần nhất |
| Góc vuông | Đoạn leo $(-1;1;0)$ | Cách thử xem một phỏng đoán đã tốt nhất chưa |
| Cách trừ khác | 1, 1 và 10 | Tính theo độ lớn thì trung vị thắng |

## Thử nghĩ xem

1. Ba cây trên cùng một loại đất cho $2$, $4$ và $9$ giỏ. Tính theo bình phương thì nên đoán số nào, và sai số bình phương trung bình là bao nhiêu? Còn nếu đoán $6$ thì sao? Hãy dùng kết quả đầu.
2. Trong khu vườn nhỏ với danh sách $(1;3;4)$, có người quên mất các loại đất và chỉ cho phép những tấm thẻ $(a;a;a)$. Bây giờ cái bóng nằm ở đâu? Hãy thử góc vuông.
3. Một người dự báo biết nhiệt độ hôm nay và đoán nhiệt độ ngày mai bằng quy tắc tốt nhất. Người hàng xóm biết nhiệt độ hôm nay và cả gió hôm nay. Quy tắc tốt nhất của người hàng xóm có thể kém hơn không?

::: {.answers}
**Lời giải.** 1. Trung bình là $5$, các bình phương $9$, $1$ và $16$ có trung bình $26/3\approx8{,}67$. Số $6$ cách trung bình $1$, nên sai số bình phương trung bình của nó là $26/3+1=29/3\approx9{,}67$. 2. Cái bóng là trung bình của tất cả, mỗi chỗ đều là $8/3$. Đoạn leo là $(-\tfrac53;\tfrac13;\tfrac43)$, đoạn đi giữa các tấm thẻ này có dạng $(s;s;s)$, và các tích cộng lại là $s\,(-\tfrac53+\tfrac13+\tfrac43)=0$. 3. Không, nếu đo bằng sai số bình phương trung bình. Người hàng xóm có quyền lờ gió đi, nên quy tắc nào của người kia cũng là một quy tắc của mình. Còn trong một ngày riêng lẻ, người hàng xóm vẫn có thể đoán sai nhiều hơn.
:::

## Ghi chú lịch sử

**Một quy tắc sửa phỏng đoán.** Năm 1945, nhà toán học trẻ David Blackwell nghe nhà thống kê Abe Girshick nói chuyện về những phép kiểm tra có thể dừng sớm, và từ đó ông không rời được thống kê nữa. Hai năm sau ông in một bài báo có cụm từ "Conditional Expectation" (kỳ vọng có điều kiện) ngay trong tên. Một ý trong bài làm việc giống như bác làm vườn san đều các giỏ. Nếu có một phỏng đoán bị những chuyện tình cờ không quan trọng chi phối, ta thay nó bằng kỳ vọng có điều kiện của nó, khi biết phần dữ liệu đáng kể. Sai số bình phương trung bình không lớn lên. C. R. Rao cũng đi đến ý này trong một bài báo năm 1945, và người ta cũng hay nhắc tên Kolmogorov ở đây. Nhiều giáo trình gọi đó là định lý Rao-Blackwell.

*Nguồn: MacTutor History of Mathematics Archive, "David Blackwell"; D. Blackwell, "Conditional Expectation and Unbiased Sequential Estimation", Annals of Mathematical Statistics 18 (1947); Encyclopedia of Mathematics, "Rao-Blackwell-Kolmogorov theorem".*
