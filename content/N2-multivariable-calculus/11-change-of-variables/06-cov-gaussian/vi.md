---
title: Hai quả chuông dễ hơn một
form: 2
quote: "Buổi tối. Đo lại bậc cửa. Hoặc là nó dài thêm một milimét, hoặc là tôi buồn ngủ."
by: "Người đo băng, trong cuốn sổ ghi buổi tối"
---

Mười một năm nay, tối nào người đo băng cũng đo bậc cửa nhà mình, để khỏi quên nghề. Suốt thời gian ấy bậc cửa không dài ra cũng chẳng ngắn đi. Các con số trong sổ thì có. Phần lớn các buổi tối, chúng hơi lớn quá hoặc hơi nhỏ quá, vài buổi thì lệch nhiều hơn, còn lệch tới hai milimét thì hiếm lắm. Mỗi tối bác chấm một chấm ở phía trên sai số của tối ấy, và các chấm đã chất thành một ngọn đồi có dáng quả chuông.

Sườn đồi trơn tru đến mức bác đã ghi luôn một công thức bên cạnh. Ở phía trên sai số $x$, tính bằng milimét, đồi cao $e^{-x^2}$. (Sai số hay chất thành dáng này là điều người ta đã thấy nhiều lần, và lý thuyết xác suất giải thích vì sao. Ở đây ta cứ tin bác.)

![Hình 1. Ngọn đồi của các buổi tối và quả chuông bao quanh nó. Ở đây mỗi chấm thay cho năm mươi buổi tối. Các chấm màu cam là những buổi sai không quá một milimét.](figs/01-vi.svg)

Ngày cuối cùng của chuyến thăm, bác hỏi một câu đơn giản. Trong $4000$ buổi tối, có bao nhiêu buổi bác đo sai không quá một milimét? Oliver mở sổ ra và bắt đầu đếm. Alice bảo không cần đếm. Các chấm lấp đều cả quả chuông. Vì thế số chấm nằm từ $-1$ đến $1$ chiếm bao nhiêu phần thì diện tích ở đó cũng chiếm bấy nhiêu phần. Vậy chỉ cần hai diện tích. Nhưng toàn bộ diện tích ấy là bao nhiêu?

## Sọt giấy

Muốn tính diện tích dưới một đường cong, ta tìm một hàm có độ dốc đúng bằng đường cong ấy, tức là một nguyên hàm. Alice thử $-\frac{e^{-x^2}}{2x}$. Độ dốc của nó là

$$e^{-x^2}+\frac{e^{-x^2}}{2x^2}$$

Phần đầu thì đúng, phần sau thì thừa. Cô sửa, và chỗ vừa sửa lại phải sửa tiếp. Tới ba giờ chiều, sọt giấy đã đầy, và mèo Euclid ngồi lên trên như một cái nắp.

Đó không phải lỗi của cô. Với quả chuông này, không có hàm nào như thế viết được bằng lũy thừa, căn, số $e$, lôgarit và các hàm lượng giác. Điều này đã được chứng minh, còn ta thì tạm tin. (Những hàm viết được như vậy gọi là hàm sơ cấp.) Cái làm cô bực là chỉ thiếu có một chút xíu. Với $x\,e^{-x^2}$, có thêm một chữ $x$ nhỏ đứng trước, thì biết ngay hàm ấy. Đó là $-\frac12e^{-x^2}$.

![Hình 2. Quả chuông, và quả chuông nhân với x. Với đường thứ hai, diện tích tới bất kỳ x nào cũng có công thức, còn với đường thứ nhất thì không.](figs/02-vi.svg)

Không có công thức thì vẫn có thể cộng từng dải. Alice lấy các dải rộng $1$ và đọc chiều cao ở chính giữa mỗi dải:

| Giữa dải | 0 | 1 và −1 | 2 và −2 | 3 và −3 |
|---|---:|---:|---:|---:|
| Chiều cao | 1 | 0,3679 | 0,0183 | 0,0001 |
| Cộng lại | 1 | 0,7358 | 0,0366 | 0,0002 |

Được $1{,}7726$. Lấy các dải mỏng hơn nhiều thì được $1{,}7725$. Quả chuông kéo dài mãi về hai phía, nhưng chân của nó thấp đến nỗi gần như chẳng nặng gì. Vậy diện tích vào khoảng $1{,}7725$. Nhưng đó là số nào? Alice nhìn nó hồi lâu. Rồi cô đem nó nhân với chính nó.

$$1{,}7725^2\approx3{,}1418$$

Cô biết một con số bắt đầu như thế. Nhưng bậc cửa thì liên quan gì tới đường tròn?

## Bạn cho quả chuông

"Trông nó lẻ loi quá," Oliver nói, mắt không rời cuốn sổ, vì cậu đang đếm tới năm thứ tư. "Cho nó thêm một quả nữa đi."

Cậu nói vậy là vì thương nó, và đó chính là lời giải. Cho một quả chuông đứng trên các số $x$, một quả khác đứng trên các số $y$, rồi nhân hai chiều cao với nhau. Nhân hai lũy thừa cùng cơ số thì cộng số mũ:

$$e^{-x^2}\cdot e^{-y^2}=e^{-(x^2+y^2)}$$

Mà $x^2+y^2$ là $r^2$, bình phương khoảng cách tới tâm. Hai quả chuông đặt vuông góc với nhau thành một đống tuyết, và đống tuyết ấy tròn. Nó chính là đống tuyết cạnh cửa, thứ dường như không có mép. Ta đã gặp nó trên cái sàn vô tận ở Chương 10.

Đống tuyết ấy có bao nhiêu tuyết? Có thể tính theo hai cách. Cách thứ nhất là cắt lát. Cắt đống tuyết dọc theo một đường mà trên đó $y$ không đổi. Trên đường này $e^{-y^2}$ là một số cố định, nên lát cắt lại là một quả chuông, chỉ thấp hơn:

| Cắt tại $y$ | 0 | 0,5 | 1 | 1,5 | 2 |
|---|---:|---:|---:|---:|---:|
| Cao bằng mấy phần quả chuông đầu | 1 | 0,78 | 0,37 | 0,11 | 0,02 |
| Diện tích lát cắt | 1,77 | 1,38 | 0,65 | 0,19 | 0,03 |

![Hình 3. Đống tuyết cắt thành lát, và sàn của nó nhìn từ trên với các đường cắt. Mỗi lát là quả chuông đầu, được hạ thấp xuống.](figs/03-vi.svg)

Gọi diện tích chưa biết là $J$. Lát cắt tại $y$ có diện tích $J\cdot e^{-y^2}$. Cộng mọi lát lại tức là cộng các chiều cao $e^{-y^2}$ dọc theo $y$, và được thêm một lần $J$ nữa. Vậy đống tuyết chứa $J\cdot J$.

## Chữ còn thiếu

Cách thứ hai là cắt vòng. Trên một vòng bán kính $r$, chỗ nào tuyết cũng cao $e^{-r^2}$, và mỗi vòng mang theo hệ số $r$, như buổi chiều chia bánh. Vậy lượng tuyết trên hình tròn bán kính $R$ là

$$2\pi\int_0^Re^{-r^2}\,r\,dr$$

Nó kia rồi, chữ cái nhỏ đứng trước mà một quả chuông thì không có. Nó từ diện tích của các vòng mà ra. Bây giờ đã biết hàm cần tìm, $-\frac12e^{-r^2}$, và tổng là

$$2\pi\cdot\frac12\left(1-e^{-R^2}\right)=\pi\left(1-e^{-R^2}\right)$$

Với $R=1$ thì được $63{,}2$ phần trăm của $\pi$, với $R=2$ được $98{,}2$, với $R=3$ đã là $99{,}99$. Hình tròn càng lớn thì tổng càng gần $\pi$, gần bao nhiêu cũng được.

![Hình 4. Đống tuyết cắt thành vòng. Các tỉ lệ đều tính từ tâm: đó là phần tuyết nằm trên hình tròn bán kính 1, 2 và 3.](figs/04-vi.svg)

Còn một kẽ hở. Các lát cắt, nếu dừng ở $-a$ và $a$, thì lấp đầy một hình vuông, còn các vòng thì lấp đầy một hình tròn. Nhưng không chỗ nào có chiều cao nhỏ hơn $0$, nên thêm sàn thì không bao giờ bớt tuyết. Hình tròn bán kính $a$ nằm trong hình vuông, và hình vuông nằm trong hình tròn bán kính $a\sqrt2$. Vì thế lượng tuyết trên hình vuông nằm giữa

$$\pi\left(1-e^{-a^2}\right)\quad\text{và}\quad\pi\left(1-e^{-2a^2}\right)$$

Cả hai đều tiến tới $\pi$, nên lượng tuyết trên hình vuông cũng tiến tới $\pi$.

![Hình 5. Một hình vuông kẹp giữa hai hình tròn.](figs/05-vi.svg)

Vậy $J\cdot J=\pi$, và vì diện tích không âm, cả quả chuông có diện tích

$$J=\sqrt\pi\approx1{,}7725$$

::: {.verse}
**Quả chuông một mình**

| Quả chuông đứng lẻ một mình,
| Tính đi tính lại, linh tinh đầy nhà.
| Giấy vò sọt đã tràn ra,
| Cậu mời một quả nữa qua ngồi kề.
|
| Hai chuông nhân lại, lạ ghê,
| Thành gò tuyết trắng, tròn về mọi phương.
| Cắt vòng, chẳng cắt như thường,
| Chữ còn thiếu ấy, vòng nhường cho ngay.
|
| Hai chuông nói được điều này,
| Một chuông cứ giấu cả ngày không khai.
:::

Câu trả lời cho người đo băng bây giờ rất ngắn. Với đoạn từ $-1$ đến $1$ thì không có mẹo nào như thế, nhưng cộng các dải mỏng thì được $1{,}494$. Chia cho $1{,}7725$ được $0{,}843$, tức là khoảng $3370$ trong $4000$ buổi tối. Đúng lúc ấy Oliver gập sổ và tuyên bố: $3381$. Cậu đã đếm sáu tiếng đồng hồ, và cậu nhìn hai dòng tính của Alice như người đi bộ nhìn người vừa xuống tàu hỏa.

Nếu chia quả chuông cho $\sqrt\pi$ thì toàn bộ diện tích của nó là $1$, và diện tích của mỗi đoạn chính là tỉ lệ cần tìm. Trong lý thuyết xác suất, quả chuông xuất hiện dưới dạng này. Ở đó người ta gọi một quả chuông như thế là **phân phối chuẩn**.

## Đống tuyết nghiêng

Thêm quả chuông thứ ba, hay lấy $n$ quả, thì cũng chẳng có gì mới. Tích của chúng cao $e^{-(x_1^2+\dots+x_n^2)}$, và khi cắt lát thì mỗi biến góp một thừa số $J$, nên tổng là tích của $n$ số $\sqrt\pi$. Nhưng trong đời thật, hai sai số ít khi là người dưng của nhau. Người đo băng còn đo cả chiều rộng bậc cửa. Nếu thước dây bị trượt và chiều dài ghi lớn quá, thì chiều rộng thường lại nhỏ quá. Các chấm của hai sai số $x$ và $y$ như thế làm thành một đống dài ra theo một hướng, chẳng hạn cao

$$e^{-(x^2+xy+y^2)}$$

Ở đây các vòng tròn không khớp. Nhưng ngày đầu tiên, một khoảnh băng nghiêng đã thành thẳng nhờ hai con số mới, và với đống tuyết này cũng làm được như vậy. Ta viết nó thành tổng bình phương:

$$x^2+xy+y^2=\left(x+\tfrac12y\right)^2+\tfrac34y^2$$

Đặt $u=x+\frac12y$ và $v=\frac{\sqrt3}2y$. Trên tờ giấy với $u$ và $v$, đống tuyết là đống tròn lúc nãy và chứa $\pi$. Bảng có hai hàng $(1;\ \frac12)$ và $(0;\ \frac{\sqrt3}2)$ có định thức $\frac{\sqrt3}2$, nên một mẩu đất khi lên giấy thì *nhỏ đi*, theo đúng hệ số ấy. Đi ngược từ giấy về mặt đất thì phải chia:

$$\frac{\pi}{\sqrt3/2}=\frac{2\pi}{\sqrt3}\approx3{,}63$$

![Hình 6. Đống tuyết nghiêng nhìn từ trên, và hình của nó trên giấy. Các elip thành đường tròn, và diện tích trên mặt đất lớn hơn trên giấy.](figs/06-vi.svg)

Không viết thành tổng bình phương cũng tìm được con số này. Hãy viết biểu thức thành bảng có hai hàng $(1;\ \frac12)$ và $(\frac12;\ 1)$: hai bình phương nằm trên đường chéo, còn một $xy$ thì chia đều cho hai ô kia. Định thức của bảng là $1\cdot1-\frac12\cdot\frac12=\frac34$, đúng bằng $\left(\frac{\sqrt3}2\right)^2$. Vậy ta chia $\pi$ cho căn của định thức ấy.

Biểu thức nào thuộc loại này mà lớn hơn $0$ ở mọi nơi trừ tâm thì cũng làm được như vậy. Ví dụ vừa rồi cho thấy vì sao. Số đứng trước $x^2$ là giá trị tại $(1;\ 0)$, nên nó lớn hơn $0$ và ta tách ra được một bình phương. Bình phương ấy, ở đây là $\left(x+\frac12y\right)^2$, bằng $0$ trên đường $x=-\frac12y$, và ở đó chỉ còn phần kia, $\frac34y^2$. Biểu thức lớn hơn $0$ ở đó, vậy phần kia cũng phải lớn hơn $0$, và nó ít hơn một biến. Nếu có nhiều biến hơn, ta làm tiếp như thế cho tới khi tất cả là bình phương.

Điều kiện kia là cần thiết. Oliver đổi một con số và viết $x^2+3xy+y^2$. Hãy đi dọc theo đường $y=-x$: ở đó biểu thức là $x^2-3x^2+x^2=-x^2$. Tại $x=1$ tuyết cao $e^1\approx2{,}7$, tại $x=2$ cao $e^4\approx54{,}6$, còn tại $x=3$ thì hơn tám nghìn. Thế thì còn gì là đống tuyết. Dọc theo đường $y=x$, biểu thức bằng $5x^2$ và chiều cao giảm về $0$, nhưng dọc theo $y=-x$ thì nó cao lên mãi, và tổng cũng lớn lên mãi.

![Hình 7. Hai chiều cao dọc theo đường y = −x. Một bên giảm về 0, bên kia vọt ra khỏi hình.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Quả chuông thứ hai đã làm lộ bí mật của quả thứ nhất ra sao.](figs/08-vi.svg)

Buổi tối, cả sọt giấy được trút vào lò, và căn phòng ấm hẳn lên nhờ những lần tính hỏng. Túi xách đã để sẵn bên cửa. Mai hai bạn xuống thung lũng, nơi chẳng ai cho thuê băng tính theo mét vuông. Người đo băng ghi con số cuối cùng vào sổ rồi nhìn hai người khách nhỏ. Lưới, vòng tròn, quả cầu, thùng gỗ, quả chuông: chỉ với cái bàn bếp, vài đồng xu và không có sông băng nào thì còn làm lại được bao nhiêu thứ trong số đó?

## Bí mật toán học

> **Tích phân Gauss.** Toàn bộ diện tích dưới quả chuông là
>
> $$\int_{-\infty}^{\infty}e^{-x^2}\,dx=\sqrt\pi$$
>
> Trong không gian $n$ chiều, với sàn là cả $\mathbb{R}^n$, tích phân của $e^{-(x_1^2+\dots+x_n^2)}$ là $\pi^{n/2}$.
>
> **Quả chuông nghiêng.** Cho $A$ là ma trận đối xứng cấp $n$. Giả sử $q(\mathbf{x})=\mathbf{x}\cdot A\mathbf{x}$ lớn hơn $0$ với mọi $\mathbf{x}\ne\mathbf{0}$. Khi đó $A$ gọi là xác định dương, và
>
> $$\int_{\mathbb{R}^n}e^{-q(\mathbf{x})}\,d\mathbf{x}=\frac{\pi^{n/2}}{\sqrt{\det A}}$$
>
> Nếu $q(\mathbf{x})\le0$ với một $\mathbf{x}\ne\mathbf{0}$ nào đó thì tích phân bằng vô cùng.

Cách đọc các ký hiệu: tích phân này mang tên Gauss, người có mặt trong phần ghi chú lịch sử. Dấu $\infty$, đọc là vô cùng, cho biết ta cộng trên cả đường thẳng, tức là lấy giới hạn khi đoạn dài ra mãi. Tích phân như thế gọi là tích phân suy rộng. $\mathbb{R}^n$ là tập hợp mọi danh sách gồm $n$ số thực, và $\mathbf{x}$ là một danh sách như thế. Với $q=x^2+xy+y^2$, ma trận $A$ có hai hàng $(1;\ \frac12)$ và $(\frac12;\ 1)$, như trong truyện.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mời thêm quả chuông thứ hai | Oliver mắt không rời cuốn sổ | Tích của hai tổng thành một tổng trên mặt phẳng |
| Một đống tuyết, hai cách tính | Lát cắt và vòng | $J\cdot J=\pi$ |
| Chữ còn thiếu | Sọt giấy đầy ắp | Nhờ hệ số $r$ mà tổng dễ tính |
| Hình vuông kẹp giữa hai hình tròn | Hình 5 | Tròn hay vuông đều cho cùng một số |
| Viết thành tổng bình phương | Các elip thành đường tròn | Tính được đống tuyết nghiêng |
| Xem số mũ trước đã | Đường $y=-x$ | Có những biểu thức chẳng cho đống tuyết nào |

## Thử nghĩ xem

1. Dưới đống tuyết cao $e^{-(2x^2+3y^2)}$ có bao nhiêu tuyết?
2. Một người khác đo kém hơn, và quả chuông của người ấy là $e^{-x^2/4}$. Diện tích của nó là bao nhiêu? Hãy dùng quả chuông đầu và một phép kéo giãn.
3. Tổng trên cả mặt phẳng là bao nhiêu nếu chiều cao là $e^{-(x+y)^2}$? Hãy nhìn đường $y=-x$ trước khi tính.

::: {.answers}
**Lời giải.** 1. Ma trận có $2$ và $3$ trên đường chéo, chỗ khác là $0$, nên định thức là $6$, và lượng tuyết là $\frac{\pi}{\sqrt6}\approx1{,}28$. Cũng có thể xem nó là tích của hai quả chuông có diện tích $\sqrt{\frac\pi2}$ và $\sqrt{\frac\pi3}$. 2. Với $x=2u$ thì chiều cao là $e^{-u^2}$, và mỗi đoạn trên đường $x$ dài gấp đôi đoạn tương ứng trên đường $u$. Vậy diện tích là $2\sqrt\pi\approx3{,}54$. 3. Trên đường $y=-x$, chỗ nào cũng cao $1$, và sống tuyết cao đều ấy kéo dài mãi. Tổng bằng vô cùng. Ma trận có định thức $1\cdot1-1\cdot1=0$, và công thức sẽ phải chia cho $0$.
:::

## Ghi chú lịch sử

**Sai số có dáng gì?** Ngày nay ta đã biết câu trả lời nên khó thấy câu hỏi từng khó ra sao. Trong những năm 1770, Laplace đề nghị vài đường cong cho sai số của phép đo, và một trong số đó có đỉnh nhọn ở chính giữa. Gauss tìm tiểu hành tinh Ceres bị thất lạc bằng phương pháp bình phương tối thiểu, trong một công trình bắt đầu từ năm 1801. Năm 1809, công trình ấy đưa ông tới đường cong $\frac a{\sqrt\pi}e^{-a^2x^2}$. Con số đứng trước làm cho toàn bộ diện tích bằng $1$, vì diện tích dưới $e^{-a^2x^2}$ là $\frac{\sqrt\pi}a$.

*Nguồn: K. Conrad, "The Gaussian integral", University of Connecticut.*

**Chứng minh có quả chuông thứ hai.** Người đầu tiên tìm ra diện tích dưới quả chuông là Laplace, năm 1774, và ông làm theo cách khác, bắt đầu từ một công thức của Euler. Cách cắt vòng là chứng minh được biết đến nhiều nhất ngày nay, và nó là của Poisson. Nhìn qua, tưởng cách này dùng được cho nhiều diện tích khác. Nhưng trong một bài báo năm 2010 mà Conrad nhắc tới, có lập luận rằng nó không giúp được cho đường cong nào thật sự khác. Nó cần một đường cong mà tích của hai bản sao chỉ phụ thuộc khoảng cách tới tâm, và điều đó lại dẫn về những quả chuông, cao hay thấp, bè hay thon.

*Nguồn: K. Conrad, "The Gaussian integral", University of Connecticut.*
