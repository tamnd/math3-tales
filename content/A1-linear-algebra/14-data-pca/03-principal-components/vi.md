---
title: Phương hướng kể được nhiều chuyện nhất
form: 2
quote: "Chúng cháu có ba mươi mốt bông mà chỉ được một cốc nước. Xin bà bảo cậu ấy lần sau đứng chỗ khác mà đếm."
by: "Luống diên vĩ dài nhất, thư gửi bà Margaret"
---

Đứng ở cổng mà nhìn vào, luống hoa dài nhất vườn bà Margaret chỉ có đúng một bông hoa. Oliver được giao đi đếm diên vĩ, vì mỗi bông cần một cốc nước. Cậu nhìn qua cổng, đếm đến một, rồi quay về với một chiếc cốc.

Bà Margaret đặt tay lên vai cậu, dắt cậu vòng sang lối đi bên cạnh luống. Ở đó có ba mươi mốt bông. Bà trồng chúng thành một hàng chạy thẳng từ cổng vào trong, và bông đầu tiên cao quá, che khuất hết các bông đứng sau.

![Hình 1. Một hàng diên vĩ nhìn từ hai chỗ. Luống hoa vẫn là một.](figs/01-vi.svg)

::: {.verse}
**Đứng ở cổng**

| Đứng ngay ở cổng mà trông,
| Oliver đếm một bông, ghi liền.
| Luống hoa ong lượn vang rền,
| Một bông đâu thể ồn lên thế này?
| Vòng qua cái máy bơm tay,
| Qua cây lê cổ, thấy đầy những hoa.
| Ba mươi mốt đóa hiện ra.
| Hoa đâu có trốn, cậu ta đứng nhầm.
:::

Alice thì vẫn nghĩ về mấy chiếc lá bí hôm trước. Chúng cũng là một đám mây điểm, mà đám mây thì nhìn được từ nhiều phía. Nhìn từ phía nào thì các điểm đứng cách xa nhau nhất? Và có phải đi hết một vòng mới biết được không?

## Mỗi chiếc lá một con số

Đây lại là năm chiếc lá ấy, đã định tâm. Hai con số cho biết mỗi lá rộng hơn và dài hơn trung bình bao nhiêu.

| Lá | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Rộng − 4 | −3 | −1 | 0 | 1 | 3 |
| Dài − 5 | −3 | −1 | 0 | 3 | 1 |

Giả sử nhãn của mỗi chiếc lá chỉ đủ chỗ cho một con số. Oliver sẽ ghi chiều rộng. Alice sẽ ghi chiều dài. Cả hai đều có phương sai $5$, nên chẳng bên nào phân biệt các chiếc lá giỏi hơn bên nào.

Nhưng đâu chỉ có hai cách. Hãy kẻ một đường thẳng bất kỳ qua gốc tọa độ, rồi từ mỗi điểm đi vuông góc tới đường thẳng ấy. Chỗ ta gặp đường thẳng là bóng của điểm. Khoảng cách từ gốc đến bóng, một phía ghi dấu cộng, phía kia ghi dấu trừ, là **tọa độ** của chiếc lá trên đường thẳng.

![Hình 2. Bóng của năm chiếc lá trên ba đường thẳng. Trên đường nghiêng, chúng nằm cách xa nhau nhất.](figs/02-vi.svg)

Để tính tọa độ, ta tả đường thẳng bằng một mũi tên $\mathbf w$ dài $1$. Cái bóng này ta đã gặp ở Chương 10: lấy từng số của chiếc lá nhân với số tương ứng của mũi tên, rồi cộng lại. Với mũi tên $(0{,}6;\ 0{,}8)$, lá 4 có tọa độ $1\cdot0{,}6+3\cdot0{,}8=3$. Vậy tọa độ là một tổ hợp của các đặc điểm, giống như cỡ và dáng ở truyện trước, còn hai con số của mũi tên chính là hai hệ số.

Sao mũi tên phải dài đúng $1$? Mũi tên dài gấp đôi thì mọi tọa độ cũng gấp đôi, và phương sai lớn gấp bốn, dù các chiếc lá chẳng hề xa nhau thêm chút nào. Nếu mũi tên dài bao nhiêu cũng được thì cứ mũi tên dài hơn là thắng. Bắt mọi mũi tên cùng dài $1$ thì cuộc thi mới công bằng.

Hướng nào cho các tọa độ có phương sai lớn nhất thì gọi là **phương chính** thứ nhất của đám mây. Cách nhìn dữ liệu theo các phương chính có tên là **phân tích thành phần chính**.

## Xoay đường thẳng

Alice đặt thước qua giữa hình rồi xoay từng chút một. Mỗi lần dừng lại, cô tính phương sai của năm tọa độ. Mũi tên ứng với góc 0° là $(1;\ 0)$, còn ứng với góc 90° là $(0;\ 1)$. Ở góc 45°, mũi tên đi về phía rộng bao nhiêu thì đi về phía dài bấy nhiêu. Mũi tên $(1;\ 1)$ đúng là như thế, nhưng dài $\sqrt2$, nên mũi tên dài $1$ phải là $(1;\ 1)/\sqrt2\approx(0{,}71;\ 0{,}71)$.

![Hình 3. Phương sai của các tọa độ khi đường thẳng xoay. Góc tính từ trục chiều rộng.](figs/03-vi.svg)

| Góc | 0° | 45° | 90° | 135° | 180° |
|---|---:|---:|---:|---:|---:|
| Phương sai | 5 | 9 | 5 | 1 | 5 |

Đường tốt nhất nghiêng 45°, nằm chính giữa chiều rộng và chiều dài. Còn ở 135° thì các cái bóng nép sát vào nhau, như những bông diên vĩ khi nhìn từ cổng. Đường tốt nhất và đường tệ nhất cách nhau đúng một góc vuông. Liệu có phải tình cờ không?

Với hai đặc điểm thì xoay thước còn được. Nhưng mỗi bông diên vĩ có bốn đặc điểm, và trong không gian bốn chiều thì số hướng để xoay nhiều vô kể. Phải có cách nào hay hơn là thử.

## Những mũi tên không chịu xoay

Cách ấy nằm trong ma trận hiệp phương sai $S$. Ta có thể đem $S$ nhân với một mũi tên, và thường thì mũi tên nhận được chỉ sang hướng khác. Chẳng hạn mũi tên $(1;\ 0)$ biến thành $(5;\ 4)$. Nhưng hai mũi tên Alice gặp ở góc 45° và góc 135° thì giữ nguyên đường thẳng của mình:

$$\begin{bmatrix}5&4\\4&5\end{bmatrix}\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}9\\9\end{bmatrix}=9\begin{bmatrix}1\\1\end{bmatrix},\qquad\begin{bmatrix}5&4\\4&5\end{bmatrix}\begin{bmatrix}-1\\1\end{bmatrix}=\begin{bmatrix}-1\\1\end{bmatrix}.$$

![Hình 4. Ma trận S xoay mũi tên đầu tiên. Hai mũi tên kia chỉ dài ra hoặc giữ nguyên.](figs/04-vi.svg)

Mũi tên không bị ma trận đẩy ra khỏi đường thẳng của mình gọi là **vector riêng**, và số lần mũi tên dài ra gọi là **trị riêng**. Ta đã quen chúng từ Chương 8, và ở đó cũng có cách tìm chúng mà không cần thước. Ở đây, mũi tên thứ nhất nghiêng 45° và có trị riêng $9$. Mũi tên thứ hai nghiêng 135° và có trị riêng $1$. Hai trị riêng đúng bằng hai phương sai mà Alice vừa tìm được bằng thước.

Không phải tình cờ. Muốn biết vì sao, hãy lấy một mũi tên khác, chẳng hạn mũi tên $(0{,}6;\ 0{,}8)$ lúc nãy. Công thức ở truyện trước cho phương sai của các tọa độ: $5\cdot0{,}6^2+5\cdot0{,}8^2+2\cdot0{,}6\cdot0{,}8\cdot4=8{,}84$. Còn một cách nữa cũng ra số ấy. Ma trận $S$ biến mũi tên thành $(6{,}2;\ 6{,}4)$. Tích vô hướng của mũi tên ban đầu với mũi tên mới là $0{,}6\cdot6{,}2+0{,}8\cdot6{,}4$, và lại bằng $8{,}84$. Lúc nào cũng vậy: muốn có phương sai dọc theo một mũi tên, ta lấy tích vô hướng của mũi tên với chính mũi tên ấy sau khi được $S$ kéo giãn.

Bây giờ ta đi tới đầu mũi tên bằng hai bước: một bước $c$ theo vector riêng thứ nhất, một bước $s$ theo vector riêng thứ hai. Độ dài của hai bước là bóng của mũi tên trên hai đường thẳng ấy: $c=(0{,}6+0{,}8)/\sqrt2\approx0{,}99$ và $s=(0{,}8-0{,}6)/\sqrt2\approx0{,}14$. Bình phương lên thì $c^2=1{,}96/2=0{,}98$ và $s^2=0{,}04/2=0{,}02$. Cộng lại được đúng $1$, như định lý Pythagoras đòi hỏi, vì hai bước vuông góc với nhau và mũi tên dài $1$.

Ma trận kéo giãn bước thứ nhất dài gấp $9$ lần và giữ nguyên bước thứ hai. Trong tích vô hướng, hai bước vuông góc nhân nhau được $0$, nên phần nào chỉ nhân với phần cùng phương: $c$ nhân với $9c$, $s$ nhân với $1s$. Vậy phương sai dọc theo một mũi tên bất kỳ dài $1$ là

$$9c^2+1s^2,\qquad\text{với}\qquad c^2+s^2=1.$$

Với mũi tên của ta thì được $9\cdot0{,}98+1\cdot0{,}02=8{,}82+0{,}02=8{,}84$. Đây là lần thứ ba ta gặp số này.

Công thức trên là một trung bình của $9$ và $1$, trong đó $c^2$ và $s^2$ cho biết mỗi số nặng bao nhiêu. Trung bình thì không bao giờ vượt quá số lớn hơn. Muốn đạt tới $9$ phải dồn hết trọng số cho số $9$, tức là $c^2=1$: mũi tên phải nằm đúng theo vector riêng thứ nhất. Trục chiều rộng nằm chính giữa hai vector riêng, nên $c^2=s^2=\tfrac12$ và trung bình là $5$, đúng như Alice đã tính.

Lập luận này chỉ cần các vector riêng vuông góc với nhau và có đủ nhiều. Chương 12 đã hứa cả hai điều ấy cho mọi ma trận đối xứng, mà ma trận hiệp phương sai thì luôn đối xứng. Có bốn đặc điểm thì có bốn vector riêng. Vector riêng ứng với trị riêng lớn nhất là phương chính thứ nhất, và chẳng ai phải đi hết một vòng nữa.

## Phương thứ hai thêm được gì

Nếu nhãn còn chỗ cho một con số nữa, số ấy nên nói một điều mới. Vì vậy ta tìm đường tốt nhất trong những đường vuông góc với đường thứ nhất. Cũng lập luận như trên, đó là vector riêng ứng với trị riêng lớn thứ hai. Trong hình của ta thì chỉ còn một đường, đường 135°.

![Hình 5. Năm chiếc lá trên hai trục mới, vẽ đúng theo số đo.](figs/05-vi.svg)

Theo phương thứ nhất, chiều rộng và chiều dài có hệ số bằng nhau, nên tọa độ thứ nhất đo cỡ lá. Theo phương thứ hai, chiều dài được cộng vào còn chiều rộng bị trừ đi, nên tọa độ thứ hai đo dáng lá. Lá 4 dài so với bề rộng của mình thì nằm phía trên trục ngang, lá 5 rộng so với bề dài của mình thì nằm phía dưới. Lá 1 nằm ngay trên trục, vì dáng ở đây tính bằng xen-ti-mét chứ không theo tỉ lệ.

Ở truyện trước, Alice nghĩ ra cỡ và dáng vì Oliver muốn một câu trả lời duy nhất. Bây giờ hai đặc điểm ấy tự hiện ra từ đám mây. Chỉ có phương sai của cỡ lá là $9$ chứ không phải $18$. Các hệ số $(1;\ 1)$ của truyện trước tạo thành một mũi tên dài $\sqrt2$, nên khi ấy mỗi tọa độ lớn gấp $\sqrt2$ lần ở đây, còn bình phương thì lớn gấp đôi.

Chiều rộng và chiều dài đi cùng nhau, với hiệp phương sai $4$. Hai tọa độ mới thì có hiệp phương sai $0$. Các lá 1, 2 và 3 có tọa độ thứ hai bằng $0$. Lá 4 và lá 5 có cùng tọa độ thứ nhất là $2{,}83$, còn tọa độ thứ hai là $1{,}41$ và $-1{,}41$. Hai tích là $4$ và $-4$, nên tổng bằng $0$. Xét về xu hướng thẳng, số thứ hai không nhắc lại điều gì số thứ nhất đã nói.

Hai trục mới có làm đám mây phân tán hơn trước không? Không. Lúc trước tổng hai phương sai là $5+5=10$, bây giờ là $9+1=10$. Tổng ấy đo các điểm nằm xa tâm đến đâu, mà điều đó thì xoay trục kiểu gì cũng vậy. Chỉ có cách chia phần là khác.

![Hình 6. Tổng phương sai giữ nguyên. Hai trục mới chia phần không đều.](figs/06-vi.svg)

Riêng tọa độ thứ nhất giữ $9/10$ tổng phương sai. Người ta nói tọa độ này **giải thích** được 90 phần trăm phương sai. Nếu không cần đến phần còn lại, ta có thể bỏ số thứ hai đi. Khi có nhiều đặc điểm, ta lấy lần lượt từng phương, cho đến khi tổng các phần đủ lớn cho việc mình cần.

## Mỗi bông diên vĩ một con số

Alice làm y như vậy với năm bông diên vĩ. Ma trận $S$ của chúng có bốn trị riêng: $5{,}844$; $0{,}070$; $0{,}013$ và $0{,}001$. Riêng trị riêng đầu đã chiếm 98,6 phần trăm của tổng, nên mỗi bông hoa chỉ cần một con số là giữ được gần hết độ phân tán của cả bốn số đo.

![Hình 7. Năm bông diên vĩ trên phương chính thứ nhất, và công thức tính tọa độ của chúng.](figs/07-vi.svg)

Các hệ số giống như một công thức nấu ăn, đọc lên là hiểu. Chiều dài cánh hoa góp phần nhiều nhất, còn chiều rộng lá đài hầu như không góp gì. Nhìn chung, bông nào có tọa độ lớn thì cánh dài, cánh rộng và đài dài. Bông 1 và bông 2 nằm tít bên trái, ba bông kia nằm bên phải, vậy là chỉ cần một đường thẳng cũng thấy được hai nhóm hoa trong vườn bà Margaret.

Một người khác, hay một máy tính khác, có thể tìm ra đúng công thức ấy nhưng mọi dấu đều ngược lại. Khi đó bông 1 và bông 2 sang bên phải. Như thế không sai, vì mũi tên và mũi tên ngược với nó cùng nằm trên một đường thẳng.

## Khi nhìn rộng nhất lại là nhìn nhầm

Oliver đã nhớ đời chuyện cái cổng. Lần sau, khi được cử đi xem luống đậu thơm, cậu đi thẳng tới bên cạnh luống rồi về báo rằng đậu nở hoa đỏ. Thật ra có cả đỏ lẫn trắng. Đậu trồng thành hai hàng, và hàng đỏ đứng trước che mất hàng trắng. Lần này thì phải đứng ở cổng mới thấy đủ hai màu.

![Hình 8. Ba đám mây hay gây rắc rối. Ở đám giữa, một chiều rộng bị ghi là 14 chứ không phải 4.](figs/08-vi.svg)

| Đám mây | Chuyện gì xảy ra | Nên làm gì |
|---|---|---|
| Vòng tròn, phía nào cũng rộng như nhau | Đường nào cũng cho cùng một phương sai, nên không có phương nào đứng đầu | Vẽ ra xem, đừng tin mũi tên |
| Một số bị ghi sai | Mũi tên chạy theo đúng một điểm, từ 45° sụp xuống còn khoảng 11° | Tìm những điểm nằm xa hẳn các điểm khác và kiểm tra lại |
| Hai hàng dài | 91 phần trăm phương sai nằm dọc theo luống, còn hai màu lại khác nhau theo chiều ngang | Xem cả những phương có phương sai nhỏ |

Chuyện ở hàng thứ hai ta đã gặp với số trung bình ở truyện 14.1: bình phương khiến một điểm ở xa trở nên rất nặng. Hàng thứ ba quan trọng nhất. Phương pháp này cho biết các vật khác nhau nhiều nhất theo hướng nào, chứ không biết bạn đang muốn tìm sự khác nhau nào.

Rắc rối về đơn vị cũng còn nguyên. Nếu các đặc điểm khác đơn vị, hãy chuẩn hóa các cột trước đã.

## Con đường đã đi

![Hình 9. Cách tìm các phương chính. Bước cuối cùng dành cho đôi mắt.](figs/09-vi.svg)

Alice viết bài này lên mặt sau mười bảy chiếc nhãn cây, mỗi nhãn một dòng, nhãn đầu tiên ghi tên bài:

::: {.verse}
**Tìm hướng mà nhìn**

| Từ điểm, đi vuông góc
| Cho tới đường kẻ xiên.
| Tọa độ là chỗ gặp,
| Trừ, cộng tùy mỗi bên.
|
| Tìm mũi tên qua S
| Chỉ dài, chẳng quay ngang.
| Mũi nào dài ra nhất
| Cho bóng trải thênh thang.
|
| Phương sau đứng vuông góc,
| Kể thêm điều chưa hay.
| Cộng phương sai các phía,
| Tổng chẳng hề đổi thay.
|
| Nhưng nếu bút ghi lầm
| Hay điều tìm quá nhỏ,
| Đứng chỗ nhìn rộng nhất
| Vẫn có khi không rõ.
:::

Vậy nhìn từ phía nào thì các điểm đứng cách xa nhau nhất? Dọc theo mũi tên mà $S$ kéo giãn nhiều nhất, và không cần đi vòng quanh mới tìm được. Nhưng con đường vừa rồi phải đi vòng qua $S$: lập bảng của mọi cặp đặc điểm trước, rồi mới tìm mũi tên. Liệu chính bảng số đã định tâm có cho ngay được các phương, và cho luôn cả chỗ đứng của từng chiếc lá không?

## Bí mật toán học

> Cho $Z$ là ma trận dữ liệu đã định tâm có $n\ge2$ hàng, $d$ cột, và $S=\frac1{n-1}Z^{\mathsf T}Z$.
>
> **Tọa độ theo vector đơn vị $\mathbf w$:** $Z\mathbf w$. Trung bình của chúng bằng $0$ và phương sai bằng $\mathbf w^{\mathsf T}S\mathbf w$.
>
> **Vector riêng:** vì $S$ đối xứng nên có các vector đơn vị $\mathbf w_1,\dots,\mathbf w_d$ đôi một vuông góc sao cho $S\mathbf w_k=\lambda_k\mathbf w_k$ và $\lambda_1\ge\lambda_2\ge\dots\ge\lambda_d\ge0$.
>
> **Phương chính:** phương sai lớn nhất theo một vector đơn vị là $\lambda_1$, đạt được theo $\mathbf w_1$. Trong các vector đơn vị vuông góc với $\mathbf w_1,\dots,\mathbf w_{k-1}$, phương sai lớn nhất là $\lambda_k$, đạt được theo $\mathbf w_k$.
>
> **Tỉ lệ:** $\lambda_1+\dots+\lambda_d$ là tổng phương sai. Nếu tổng ấy khác $0$, phương thứ $k$ giải thích được tỉ lệ $\lambda_k/(\lambda_1+\dots+\lambda_d)$. Tọa độ theo hai phương $\mathbf w_k$ khác nhau có hiệp phương sai bằng $0$.

Chữ $\lambda$ là chữ l của tiếng Hy Lạp, đọc là lam-đa. Ký hiệu $\lambda_1\ge\lambda_2$ nghĩa là số thứ nhất lớn hơn hoặc bằng số thứ hai. Nếu hai trị riêng bằng nhau, như ở vòng tròn, thì hai phương của chúng không cố định, và cặp phương vuông góc nào trong mặt phẳng ấy cũng dùng được. Với các chiếc lá thì $\mathbf w_1=(1;\ 1)/\sqrt2$ và $\mathbf w_2=(-1;\ 1)/\sqrt2$. Trong tiếng Anh, tọa độ theo phương chính gọi là score.

Vì sao hiệp phương sai của hai tọa độ bằng $0$? Vì nó bằng $\mathbf w_1^{\mathsf T}S\mathbf w_2=\lambda_2\,\mathbf w_1^{\mathsf T}\mathbf w_2$, mà tích sau cùng bằng $0$ do hai mũi tên vuông góc.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tọa độ trên một đường thẳng | Bóng của một điểm | Cho mỗi vật một con số |
| Phương chính thứ nhất | Lối đi bên cạnh luống, nơi thấy đủ mọi bông hoa | Thấy các điểm cách xa nhau nhất |
| Vector riêng của $S$ | Mũi tên dài ra mà không bị xoay | Tìm hướng mà không phải thử hết |
| Phương thứ hai | Lá 4 ở trên trục, lá 5 ở dưới trục | Thêm điều mà số thứ nhất chưa nói |
| Tỉ lệ phương sai | Hai thanh dài bằng nhau | Quyết định giữ lại bao nhiêu con số |
| Lời nhắc | Hàng hoa đỏ che mất hàng hoa trắng | Nhớ rằng lớn chưa chắc đã quan trọng |

## Thử nghĩ xem

1. Ở một khu vườn khác, các chiếc lá có $S=\begin{bmatrix}3&0\\0&7\end{bmatrix}$, trong đó chiều rộng đứng trước. Nếu chỉ ghi một con số lên nhãn thì bạn ghi số nào, và số ấy giữ được bao nhiêu phần phương sai?
2. Một chiếc lá bí mới rộng $6$ xen-ti-mét, dài $9$ xen-ti-mét. Dùng các trung bình cũ là $4$ và $5$, hãy tìm hai tọa độ của lá này. Lá có to không? Có dài so với bề rộng của mình không?
3. Mọi điểm của một đám mây nằm trên cùng một đường thẳng nghiêng. Nếu có hai đặc điểm thì hai trị riêng bằng bao nhiêu?

::: {.answers}
**Lời giải.** 1. Chiều dài. Ma trận kéo giãn $(1;\ 0)$ dài gấp $3$ và $(0;\ 1)$ dài gấp $7$, nên hai trục có sẵn đã là hai phương chính. Tỉ lệ là $7/10$. 2. Hai độ lệch là $2$ và $4$. Tọa độ thứ nhất là $(2+4)/\sqrt2\approx4{,}24$, tọa độ thứ hai là $(4-2)/\sqrt2\approx1{,}41$. Lá này to hơn cả năm chiếc lá kia, và so với bề rộng thì cũng dài như lá 4. 3. Trị riêng thứ hai bằng $0$, vì các điểm không phân tán chút nào theo phương vuông góc với đường thẳng. Trị riêng thứ nhất là tổng phương sai.
:::

## Ghi chú lịch sử

**Con la tên là Dynamite.** Harold Hotelling đặt tên cho phương pháp này vào năm 1933, trong một bài báo về nhiều số đo có liên hệ với nhau. Ông viết: "Chúng ta sẽ gọi đây là phương pháp các thành phần chính." Trước đó, trong Thế chiến thứ nhất, quân đội cho rằng ông hợp nhất với việc chăm sóc la. Một con la tên là Dynamite, nghĩa là thuốc nổ, đá ông gãy chân. Vì thế ông không phải ra trận, và đến tháng 2 năm 1919 thì giải ngũ.

*Nguồn: "Harold Hotelling", MacTutor History of Mathematics Archive; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ P.*

**Khi vài con số bị sai.** Chỉ vài lần lỡ bút là đủ làm các phương chính quay đi chỗ khác. Năm 2009, Emmanuel Candès, Xiaodong Li, Yi Ma và John Wright hỏi liệu có sửa được một bảng số khi vài ô bị sai nặng mà không ai biết là ô nào. Họ chứng minh rằng, với những điều kiện thích hợp, có thể tách đúng bảng ấy thành hai bảng: một bảng chỉ cần vài phương, và một bảng gần như toàn số $0$, chứa các chỗ sai. Một ví dụ của họ là đoạn phim từ chiếc máy quay canh một nơi nào đó. Phông nền vào bảng thứ nhất, còn những gì chuyển động phía trước vào bảng thứ hai.

*Nguồn: E. J. Candès, X. Li, Y. Ma và J. Wright, bài báo về các thành phần chính của một bảng có ô sai, arXiv 0912.3599, 2009.*
