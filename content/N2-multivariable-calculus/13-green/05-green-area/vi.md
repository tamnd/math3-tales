---
title: Bánh xe trượt ngang
form: 2
quote: "Cả đời tôi nằm trên giấy, thế mà người ta vẫn hỏi tôi cắt được mấy gánh cỏ khô."
by: "Tấm bản đồ nông trại, vẽ bằng mực nâu"
---

Thửa ruộng cạnh đám yến mạch là của ông hàng xóm, bác trồng cỏ thuê để lấy cỏ khô. Năm nay thư của ông có đúng hai câu. Câu thứ nhất nói ông muốn mỗi bước hàng rào một đồng, mỗi bước là một mét. Câu thứ hai nói nếu bác thích thì đổi lại, cứ mỗi trăm mét vuông cỏ một đồng, miễn là có người không giẫm lên cỏ mà vẫn nói được ruộng rộng bao nhiêu. Còn một tuần nữa là đến vụ cắt. Cỏ cao ngang thắt lưng, và trong tuần này thì chẳng ai bước vào ruộng cỏ.

"Rào hay cỏ," bác hỏi, "đằng nào tôi trả ít hơn?"

Cậu Oliver cho rằng đằng nào cũng thế. Rào ai dài hơn thì ruộng người ấy rộng hơn, vậy cứ đếm cọc là xong.

## Ba thửa ruộng, hàng rào dài bằng nhau

Cô bé Alice vẽ cho cậu ba thửa ruộng. Ở đây một đơn vị là mười mét, và thửa nào cũng có hàng rào dài $20$ đơn vị.

| Thửa ruộng | Hàng rào | Diện tích |
|---|---:|---:|
| $9$ nhân $1$ | $9+1+9+1=20$ | $9$ |
| $8$ nhân $2$ | $8+2+8+2=20$ | $16$ |
| $5$ nhân $5$ | $5+5+5+5=20$ | $25$ |

![Hình 1. Ba thửa ruộng cùng có hàng rào dài 20. Diện tích là 9, 16 và 25.](figs/01-vi.svg)

Hàng rào dài như nhau, mà thửa cuối cho gần gấp ba lần cỏ của thửa đầu. Vậy độ dài hàng rào không nói được diện tích. Nhưng thửa ruộng ông hàng xóm nhắc đến lại không phải hình chữ nhật. Thửa ấy có năm góc. Bắt đầu từ góc cạnh đám yến mạch, tính theo đơn vị về phía đông rồi về phía bắc, các góc nằm ở $(0;\ 0)$, $(4;\ 0)$, $(5;\ 3)$, $(2;\ 5)$ và $(-1;\ 2)$.

::: {.verse}
**Tính tiền theo hàng rào**

| Ông đi đếm cọc quanh rào,
| Rào dài bao bước, tiền cao bấy nhiêu.
| Ruộng kia như dải lụa điều,
| Gà xoay còn vướng, cỏ nhiều được đâu.
| Ruộng vuông, rào ngắn, cỏ sâu,
| Mới là chỗ để đàn trâu no lòng.
:::

## Ngọn gió có rot bằng 1

Đi một vòng quanh ruộng thì biết được một con số về bên trong: tổng của rot trên mọi chỗ. Thường thì tổng ấy rắc rối. Nhưng giả sử rot bằng $1$ ở khắp nơi. Khi đó mỗi mẩu ruộng rộng bao nhiêu thì góp bấy nhiêu, và tổng chính là diện tích.

Vậy ta tìm một ngọn gió có rot bằng $1$. Ngọn gió đơn giản nhất chỉ thổi lên phía bắc, và càng sang đông càng mạnh: cách mốc một khoảng $x$ thì sức mạnh là $x$. Đó là gió $(0;\ x)$. Cứ sang đông một bước thì phần lên bắc tăng $1$, còn phần sang đông không có. Thế nên theo định lý Green

$$\oint x\,dy=\iint_D1\,dA=\text{diện tích của }D.$$

Chẳng ai phải đợi đến khi ngọn gió ấy thổi. Ta cứ tự điền số vào. Ở mỗi bước nhỏ, ta ghi xem bước ấy lên bắc được bao nhiêu, đó là $dy$, và ta đang đứng cách mốc bao xa về phía đông, đó là $x$, rồi nhân hai số với nhau.

Không cần gió cũng thấy được điều này. Kẻ đường $x=0$ chạy lên bắc và coi đó là một bức tường. Một bước nhỏ $dy$ đi lên dọc hàng rào phía đông quét một dải mỏng từ tường đến rào, diện tích $x\,dy$. Như vậy là thừa, vì dải bắt đầu từ tường chứ không từ hàng rào phía tây. Nhưng trên đường về, ta lại đi xuống dọc hàng rào phía tây. Ở đó $dy$ âm, và đúng phần từ tường đến rào phía tây bị trừ đi. Còn lại là dải nằm trong ruộng.

![Hình 2. Đi lên dọc rào phía đông thì cộng cả dải tính từ tường. Đi xuống dọc rào phía tây thì trừ đi phần nằm ngoài ruộng. Ở đây thửa ruộng được vẽ lùi sang đông để không vắt ngang bức tường.](figs/02-vi.svg)

## Năm góc

Dọc theo một cạnh thẳng, $x$ thay đổi đều. Vì thế giá trị trung bình của $x$ nằm ở chính giữa hai đầu, và cạnh ấy góp giá trị ở giữa nhân với độ tăng của $y$. Alice chỉ cần mỗi cạnh một dòng:

| Cạnh | Độ tăng của $y$ | $x$ ở giữa | Tích |
|---|---:|---:|---:|
| $(0;\ 0)$ đến $(4;\ 0)$ | $0$ | $2$ | $0$ |
| $(4;\ 0)$ đến $(5;\ 3)$ | $3$ | $4\frac12$ | $13\frac12$ |
| $(5;\ 3)$ đến $(2;\ 5)$ | $2$ | $3\frac12$ | $7$ |
| $(2;\ 5)$ đến $(-1;\ 2)$ | $-3$ | $\frac12$ | $-1\frac12$ |
| $(-1;\ 2)$ đến $(0;\ 0)$ | $-2$ | $-\frac12$ | $1$ |
| Số của vòng | $0$ | | $20$ |

Cạnh cuối nằm ở phía tây bức tường. Ở đó $x$ âm mà ta lại đi xuống, nên tích vẫn dương. Diện tích là $20$ ô vuông, mỗi ô mười mét nhân mười mét. Vậy thửa ruộng rộng $2000$ mét vuông, mà chẳng ai phải giẫm lên cỏ.

![Hình 3. Thửa ruộng năm góc. Ở mỗi cạnh ghi x ở giữa nhân với độ tăng của y, tổng là 20.](figs/03-vi.svg)

Còn những ngọn gió khác cũng có rot bằng $1$: gió $(-y;\ 0)$ và một nửa của gió xoay, $\bigl(-\frac y2;\ \frac x2\bigr)$. Ngọn gió cuối này cho một quy tắc dễ nhớ. Lấy một cạnh từ $(a;\ b)$ đến $(c;\ d)$. Giá trị ở giữa của $x$ là $\frac{a+c}2$, còn $y$ tăng $d-b$. Giá trị ở giữa của $y$ là $\frac{b+d}2$, còn $x$ tăng $c-a$. Vậy cạnh ấy cho

$$\frac12\Bigl[\frac{a+c}2\,(d-b)-\frac{b+d}2\,(c-a)\Bigr]=\frac12\,(ad-bc),$$

vì khi nhân các dấu ngoặc ra thì $ab$ và $cd$ triệt tiêu. Mỗi cạnh cho một nửa định thức của hai đầu cạnh. Đây là diện tích của tam giác tạo bởi cạnh ấy và điểm $(0;\ 0)$, mang dấu trừ nếu cạnh đi quanh điểm này theo chiều kim đồng hồ. Với thửa ruộng của ta, các tích chéo $ad-bc$ là $0$, $12$, $19$, $9$ và $0$. Tổng là $40$, một nửa lại là $20$. Vì ta nhân chéo qua chéo lại như xỏ dây ủng, quy tắc này có tên là **công thức dây giày**.

![Hình 4. Ba tam giác từ góc đầu tiên, diện tích 6, 9½ và 4½. Hai cạnh bắt đầu hoặc kết thúc ở góc này không cho tam giác nào.](figs/04-vi.svg)

Để cho chắc, Oliver đi thêm một vòng theo chiều kia, và được $-20$. Thế thì ông hàng xóm phải trả tiền mới đúng. Đi theo chiều kim đồng hồ thì được diện tích mang dấu trừ, như ở Chương 13.1. Còn hàng rào tự cắt mình thì có thể cho một con số vô nghĩa: theo $(0;\ 0)$, $(2;\ 2)$, $(2;\ 0)$, $(0;\ 2)$ thì tổng là $0$, vì ta đi quanh nửa này của chiếc nơ ngược chiều kim đồng hồ, còn nửa kia thì theo chiều kim đồng hồ.

## Nơi không ai đi vào

Có một nơi mà quanh năm chẳng ai được bước vào. Bên kia sườn đông ngọn núi, tám tảng đá nằm dọc một con đường vòng, người ta gọi là vành đá, và ở giữa là chỗ sếu làm tổ. Tính bằng ki lô mét, các tảng đá ở $(4;\ 0)$, $(7;\ 1)$, $(9;\ 4)$, $(8;\ 7)$, $(5;\ 9)$, $(2;\ 8)$, $(0;\ 5)$ và $(1;\ 2)$. Các tích chéo cộng lại là

$$4+19+31+37+22+10-5-8=110.$$

Vậy đàn sếu có $55$ ki lô mét vuông, nếu nối các tảng đá bằng đoạn thẳng. Ở hai cạnh cho số âm, người đi có điểm $(0;\ 0)$ bên tay phải.

![Hình 5. Vành đá với tám tảng đá. Diện tích tính được chỉ từ các tảng đá.](figs/05-vi.svg)

## Chiếc ủng trên cỏ ướt

Nếu hàng rào cong ở khắp nơi thì sao? Khi ấy phải chia ra rất nhiều cạnh ngắn. Trên đường về, men theo con mương, chính chiếc ủng của Oliver mách cho một cách hay hơn: cậu trượt chân. Chỗ cậu bước đi thì dấu ủng nối nhau từng cái một, còn chỗ ủng trượt ngang thì chỉ có một vệt dài, không có dấu nào. Ai đếm dấu ủng thì chỉ đếm được phần đường đi tới.

Alice nghĩ đến một chiếc bánh xe. Đẩy bánh xe nhỏ theo đúng hướng của bánh thì bánh lăn, và ta đếm được. Đẩy sang ngang thì bánh chỉ trượt mà không quay. Đẩy chéo thì vừa lăn vừa trượt, và chỉ phần theo hướng của bánh là được đếm. Vậy bánh xe cũng đếm một tổng, giống như tổng dọc theo một ngọn gió.

![Hình 6. Ba lần đẩy, lần nào cũng dài 5. Bánh xe đếm được 5, 0 và 3.](figs/06-vi.svg)

Buổi tối, tấm bản đồ nông trại nằm trên bàn trong nhà kho, mỗi đơn vị vẽ thành một xăng ti mét. Alice đặt một cái thước dài ở phía dưới thửa ruộng. Cô lấy một cái que mảnh dài $10$ xăng ti mét. Một đầu que, gọi là khuỷu, trượt dọc theo thước. Đầu kia là đầu dò, dùng để lần theo hàng rào trên bản đồ. Ngay ở đầu dò có gắn một bánh xe nhỏ, chỉ lăn được theo hướng vuông góc với que.

![Hình 7. Cái que có khuỷu nằm trên thước. Đầu dò đi quanh thửa ruộng trên bản đồ, bánh xe chỉ lăn theo hướng vuông góc với que. Que nét đứt là cũng cái que ấy ở một vị trí trước đó. Bên dưới: một bước dài 1 dọc theo que, và cũng bước ấy sau khi xoay sang trái một phần tư vòng.](figs/07-vi.svg)

Bánh xe này đếm gì? Bánh xe đếm như thể có một ngọn gió mạnh $1$, ở chỗ nào cũng thổi vuông góc với que. Trong nhà kho chẳng có ngọn gió nào như thế, nhưng ta vẫn tìm được hai phần của gió rồi dùng định lý.

Giả sử đầu dò ở độ cao $y$ so với thước. Que, độ cao và thước làm thành một tam giác vuông. Cạnh dài nhất là $10$, cạnh đi lên là $y$. Vậy ai đi dọc theo que một đoạn dài $1$ thì lên được $\frac y{10}$. Bây giờ xoay bước nhỏ ấy sang trái một phần tư vòng. Khi đó bước ấy vuông góc với que, đúng hướng của gió. Phần vừa đi lên bắc nay thành đi sang tây. Vậy phần sang đông của gió là $-\frac y{10}$. Còn phần vừa đi sang đông nay thành đi lên bắc. Phần này lớn bao nhiêu là tùy que dốc đến đâu, tức là chỉ phụ thuộc vào độ cao $y$.

Giờ ta tìm rot. Đi sang đông mà giữ nguyên độ cao thì que vẫn dốc như cũ, phần lên bắc không đổi, nên độ dốc của phần này là $0$. Đi lên bắc thì phần sang đông $-\frac y{10}$ có độ dốc là $-\frac1{10}$. Vậy rot là $0-\bigl(-\frac1{10}\bigr)=\frac1{10}$, ở mọi nơi như nhau. Và số của vòng bằng một phần mười diện tích.

Alice đưa đầu dò đi một vòng qua năm góc. Bánh xe lăn tới, lăn lui, trượt, kêu ken két, và cuối cùng phần lăn tới nhiều hơn phần lăn lui đúng $2$ xăng ti mét. Mười lần hai là $20$.

Que phải đủ dài để đầu dò tới được mọi chỗ của hàng rào, và khuỷu phải luôn ở cùng một phía. Được thế thì hàng rào ngoằn ngoèo đến đâu cũng không sao.

## Con đường đã đi

![Hình 8. Từ lá thư có hai câu đến chiếc bánh xe trượt ngang.](figs/08-vi.svg)

Bác trồng cỏ chọn câu thứ hai trong thư và đếm ra hai mươi đồng. Trên bản đồ, năm cạnh dài $4$, $3{,}16$, $3{,}61$, $4{,}24$ và $2{,}24$, cộng lại là $17{,}25$. Vậy hàng rào dài hơn $172$ mét một chút, và theo câu thứ nhất thì bác phải trả $172$ đồng. Ông hàng xóm viết lại rằng đã thế thì ông thà lấy con dê.

::: {.verse}
**Chiếc bánh xe nhỏ**

| Đẩy tới thì tôi lăn,
| Đẩy ngang thì tôi trượt.
| Ruộng rộng hẹp bao nhiêu,
| Tôi chưa hề nhìn được.
|
| Người ta dắt tôi đi
| Một vòng quanh bờ giậu.
| Về nhà đọc số lăn,
| Biết ruộng bao nhiêu mẫu.
:::

Từ đầu đến giờ ta chỉ đếm phần gió thổi *dọc theo* hàng rào. Nhưng gió còn thổi *băng qua* rào, vào ở phía này, ra ở phía kia, và đưa mùi cỏ khô đến tận nhà bếp. Đếm phần gió ấy thì ta biết được điều gì?

## Bí mật toán học

> **Diện tích tính từ biên:** với mọi miền $D$ mà định lý Green đúng, biên đi ngược chiều kim đồng hồ, diện tích của $D$ là $\oint_{\partial D}x\,dy=-\oint_{\partial D}y\,dx=\dfrac12\oint_{\partial D}x\,dy-y\,dx$.
>
> **Công thức dây giày:** nếu một hàng rào kín có các góc $(x_1;\ y_1),\dots,(x_n;\ y_n)$, kể ngược chiều kim đồng hồ, và không tự cắt, thì diện tích bằng một nửa tổng của mọi $x_i\,y_{i+1}-x_{i+1}\,y_i$. Sau góc cuối lại đến góc đầu.
>
> **Bánh xe trên que:** nếu khuỷu trượt trên một đường thẳng và bánh xe chỉ lăn theo hướng vuông góc với que dài $L$, thì sau một vòng bánh xe lăn được một đoạn bằng diện tích chia cho $L$.

Cả ba dòng đều là định lý Green cho những ngọn gió có rot không đổi. Ở dòng đầu, rot bằng $1$, với gió $(0;\ x)$, gió $(-y;\ 0)$ và một nửa gió xoay. Ở dòng thứ ba, rot bằng $\frac1L$. Đi theo chiều kim đồng hồ thì dòng nào cũng cho số đối.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàng rào và diện tích | 9 nhân 1 và 5 nhân 5 | Đừng trả tiền theo hàng rào |
| Diện tích là $\oint x\,dy$ | Các dải từ tường đến rào | Đo thửa ruộng mà không bước vào |
| Công thức dây giày | Các tam giác từ một điểm, có dấu | Tính diện tích chỉ từ các góc |
| Dấu của diện tích | Ông hàng xóm phải trả tiền | Biết mình đã đi ngược chiều |
| Bánh xe trượt ngang | Chiếc ủng trên cỏ ướt | Đo thửa ruộng ngoằn ngoèo trên bản đồ |

## Thử nghĩ xem

1. Một thửa ruộng có các góc $(0;\ 0)$, $(6;\ 0)$, $(6;\ 2)$, $(3;\ 2)$, $(3;\ 5)$ và $(0;\ 5)$. Hãy tìm diện tích bằng $x\,dy$. Những cạnh nào không góp gì?
2. Một elip được đi theo $x=3\cos t$, $y=2\sin t$, với $t$ từ $0$ đến $2\pi$. Diện tích của elip là bao nhiêu?
3. Có người làm cái que dài gấp đôi, $20$ xăng ti mét. Đi quanh cũng thửa ruộng ấy trên bản đồ thì bánh xe lăn được bao xa? Que ngắn có lợi gì, que dài có lợi gì?

::: {.answers}
**Lời giải.** 1. Cạnh ở $x=6$ lên được $2$, góp $12$. Cạnh ở $x=3$ lên được $3$, góp $9$. Tất cả là $21$. Các cạnh đi sang đông hoặc sang tây không góp gì vì ở đó $y$ không tăng, còn cạnh ở $x=0$ không góp gì vì ở đó $x$ bằng $0$. 2. $dy=2\cos t\,dt$, nên $\oint x\,dy=\int_0^{2\pi}6\cos^2t\,dt=6\pi$. Giá trị trung bình của $\cos^2t$ là một nửa. Tổng quát, diện tích elip là $\pi ab$. 3. Được $1$ xăng ti mét. Que ngắn thì bánh xe lăn xa hơn, đọc số chính xác hơn. Que dài thì đo được những thửa lớn hơn.
:::

## Ghi chú lịch sử

**Nhờ bác thợ rèn làm cho một cái.** Dụng cụ đo diện tích bằng cách đi một vòng quanh hình gọi là máy đo diện tích, tiếng Anh là planimeter. Johann Martin Hermann nghĩ ra năm $1814$, mười năm sau Tito Gonnella cũng nghĩ ra mà không biết đến ông. Năm $1854$, Jakob Amsler làm một chiếc đơn giản có hai cánh tay, và xưởng của ông ở Schaffhausen đã làm khoảng $50\,000$ chiếc khi ông còn sống. Thợ đóng tàu và kỹ sư đường sắt cần đến chúng. Holger Prytz, một sĩ quan kỵ binh Đan Mạch, tìm ra một kiểu còn đơn giản hơn: một thanh sắt uốn cong, một đầu nhọn, đầu kia là một lưỡi như chiếc rìu nhỏ, không có bộ phận nào quay. Khi người khác bán những kiểu cải tiến đắt tiền, ông khuyên các kỹ sư cứ nhờ thợ rèn trong làng làm theo mẫu cũ. Ở dụng cụ của ông, mọi thứ cũng nhờ vào một lưỡi sắt đi tới thì dễ mà không chịu trượt sang ngang.

*Nguồn: R. L. Foote và E. Sandifer, "Area Without Integration: Make Your Own Planimeter"; J. J. O'Connor và E. F. Robertson, "Jakob Amsler", MacTutor.*
