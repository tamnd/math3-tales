---
title: Bí mật của số 0
form: 2
quote: "Cậu ấy chẳng treo gì lên tôi, rồi cúi chào. Chưa ai bỏ mặc tôi một cách đúng đắn đến thế."
by: "Chiếc đòn cân trong vườn giáo sư"
---

Cái cân trong vườn giáo sư Abel không đứng trên thứ gì cả. Đó chỉ là một chiếc đòn dài và nhẹ, có ba cái móc, hai móc ở hai đầu và một móc ở giữa, lơ lửng phía trên luống xà lách, cao ngang đỉnh đầu Oliver. Một quả bóng bay lớn buộc ở móc giữa nâng vừa đúng sức nặng của chiếc đòn, nên chiếc đòn cứ lơ lửng, không lên mà cũng không xuống.

Trên cỏ có một hộp quả cân bằng sắt, quả nào cũng như quả nào, và một hộp bóng bay nhỏ. Mỗi quả bóng kéo lên mạnh đúng bằng một quả cân kéo xuống. Quả cân thì treo dưới móc. Bóng thì buộc dây vào móc, còn quả bóng nổi phía trên đòn. Giáo sư chỉ hỏi một câu. Treo gì lên các móc để chiếc đòn vẫn đứng yên?

![Hình 1. Chiếc đòn lơ lửng. Móc trái treo x quả cân, móc phải treo y quả, móc giữa treo z quả.](figs/01-vi.svg)

Oliver trả lời trước tiên. Cậu không treo gì bên trái, không treo gì bên phải, cũng không treo gì ở giữa. Chiếc đòn đứng yên. Cậu cúi chào luống xà lách.

## Hai điều kiện để đứng yên

Không ai bảo cậu sai được. Nhưng một chiếc đòn có thể mất thăng bằng theo hai kiểu, và cô bé Alice muốn viết cả hai ra giấy.

Đòn có thể **nghiêng**. Chuyện này xảy ra khi một đầu nặng hơn đầu kia. Móc giữa không làm đòn nghiêng, vì móc ấy nằm đúng điểm mà đòn xoay quanh. Vậy hai đầu phải nặng như nhau: $x=y$, hay $x-y=0$.

Đòn cũng có thể **bay lên hoặc chìm xuống**. Chuyện này xảy ra khi mọi thứ treo trên đó có tổng khác $0$. Vậy phải có $x+y+z=0$. Ở đây một quả bóng tính là $-1$, vì bóng làm ngược lại việc của quả cân.

$$x-y=0,\qquad x+y+z=0.$$

Vế phải lần nào cũng là $0$. Hệ có mọi vế phải bằng $0$ gọi là **hệ thuần nhất**. Hệ như thế lúc nào cũng có nghiệm, chính là nghiệm của Oliver: mọi ẩn đều bằng $0$. Người ta gọi đó là **nghiệm tầm thường**. Nghiệm này luôn đúng, và chẳng cho ta biết gì về chiếc đòn. Điều cần hỏi là ngoài ra còn nghiệm nào nữa.

Alice thử. Cô treo một quả cân bên trái, đòn nghiêng. Cô treo thêm một quả bên phải, đòn nằm ngang lại nhưng từ từ chìm xuống luống xà lách. Thế là cô buộc bóng vào móc giữa.

| Trái $x$ | Phải $y$ | Giữa $z$ | $x-y$ | $x+y+z$ | Chiếc đòn ra sao |
|---:|---:|---:|---:|---:|---|
| 1 | 0 | 0 | 1 | 1 | nghiêng và chìm |
| 1 | 1 | 0 | 0 | 2 | nằm ngang, chìm |
| 1 | 1 | −1 | 0 | 1 | nằm ngang, chìm chậm hơn |
| 1 | 1 | −2 | 0 | 0 | đứng yên |

![Hình 2. Lần thử đầu, lần thứ hai và lần cuối trong bảng. Chỉ lần cuối cho số 0 ở cả hai phương trình.](figs/02-vi.svg)

Bây giờ đòn mang hai quả cân, hai quả bóng, mà vẫn đứng yên như lúc đầu. Vậy ngoài nghiệm tầm thường vẫn còn một nghiệm nữa.

Nhìn dạng bậc thang thì biết trước được điều ấy. Có ba ẩn mà chỉ có hai phương trình. Vậy có nhiều nhất hai phần tử trụ, và ít nhất một ẩn được tự do. Ẩn tự do muốn chọn số nào cũng được, thế thì ta chọn một số khác $0$. Hệ thuần nhất nào có số ẩn nhiều hơn số phương trình cũng vậy: ngoài nghiệm tầm thường, bao giờ cũng còn nghiệm khác.

![Hình 3. Sau một bước khử, hai cột đầu có phần tử trụ. Ẩn thứ ba tự do.](figs/03-vi.svg)

## Muốn lấy mấy lần cũng được

Một cách treo đã giữ đòn đứng yên thì treo gấp đôi lên, đòn vẫn đứng yên. Số $0$ nhân mấy lần vẫn là $0$. Vậy $(2;2;-4)$ đúng, $(3;3;-6)$ cũng đúng, và cả cách treo ngược lại $(-1;-1;2)$ cũng đúng, mỗi đầu một quả bóng, ở giữa hai quả cân. Tất cả đều có dạng

$$\begin{pmatrix}x\\y\\z\end{pmatrix}=t\begin{pmatrix}1\\1\\-2\end{pmatrix}.$$

Hai cách treo khác nhau mà đều giữ đòn đứng yên thì treo chung cũng được, vì $0+0=0$. Để xem tận mắt, hai bạn đặt chiếc đòn vào giữa hai cây cọc. Giờ đòn trượt lên trượt xuống được như cánh cửa sổ kéo, nhưng không nghiêng được nữa. Chỉ còn điều kiện thứ hai, $x+y+z=0$. Có một phần tử trụ, nên $y$ và $z$ đều tự do. Ta lần lượt cho từng ẩn bằng 1.

| Chọn | Khi đó | Trên đòn có |
|---|---|---|
| $y=1$, $z=0$ | $x=-1$ | bên phải một quả cân, bên trái một quả bóng |
| $y=0$, $z=1$ | $x=-1$ | ở giữa một quả cân, bên trái một quả bóng |

Hai nghiệm này gọi là các **nghiệm đặc biệt**, mỗi ẩn tự do ứng với một nghiệm. Ở nhiều giáo trình, cả bộ như thế gọi là *hệ nghiệm cơ bản*. Muốn có $y=5$ và $z=2$ thì treo nghiệm thứ nhất năm lần, nghiệm thứ hai hai lần, còn $x$ tự khắc đúng. Mọi nghiệm đều dựng được như thế từ $n-r$ nghiệm đặc biệt, với $n$ là số ẩn và $r$ là hạng. Bởi vì ta luôn có thể treo các nghiệm đặc biệt đủ số lần để mỗi ẩn tự do nhận đúng giá trị mình muốn. Khi ấy các ẩn có phần tử trụ không còn gì để chọn nữa, vì các hàng đã định sẵn cả rồi.

Hóa đơn của bà bán bánh thì không như vậy. Giá $7$ và $3$ khớp với hộp $10$ đồng, giá $2$ và $8$ cũng khớp. Cộng hai bảng giá lại thì được $9$ và $11$, và hộp bánh thành $20$ đồng. Vế phải khác $0$ thì cũng cộng dồn lên, mà mười cộng mười đâu còn là mười.

::: {.verse}
**Số 0**

| Mười mà trừ đi mười,
| Còn lại đúng mình tôi.
| Nhân tôi lên hai lượt,
| Vẫn chỉ là tôi thôi.
|
| Cộng tôi với chính tôi,
| Chẳng thấy tôi lớn lên.
| Cắt đôi tôi ra thử,
| Nửa nào cũng còn nguyên.
|
| Muốn tìm tôi, xin mời
| Ra hàng bánh mà coi:
| Giữa chiếc bánh vòng ấy,
| Chỗ trống chính là tôi.
:::

## Một vòng về lại chỗ cũ

Nhìn theo cột thì chuyện này có một dáng khác. Mỗi móc có hai con số, một số cho nghiêng và một số cho chìm. Một quả cân ở móc trái ứng với $(1;1)$, ở móc phải ứng với $(-1;1)$, ở móc giữa ứng với $(0;1)$. Ta vẽ chúng thành những bước chân. Cách treo giữ đòn đứng yên chính là bước thứ nhất một lần, bước thứ hai một lần, rồi bước thứ ba đi giật lùi hai lần:

$$1\begin{pmatrix}1\\1\end{pmatrix}+1\begin{pmatrix}-1\\1\end{pmatrix}-2\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}.$$

![Hình 4. Một bước cho móc trái, một bước cho móc phải, và hai bước lùi cho hai quả bóng. Đi hết thì về đúng chỗ xuất phát.](figs/04-vi.svg)

Vậy mỗi nghiệm của hệ thuần nhất là bản chỉ đường cho một vòng về lại chỗ cũ. Hễ có một vòng như thế (không kể chuyện đứng yên một chỗ) thì móc nào có mặt trong vòng ấy cũng bỏ đi được, vì các móc kia làm đòn nghiêng, đòn chìm thay cho móc ấy. Ở đây, hai quả cân ở giữa làm đúng việc mà một quả bên trái cùng một quả bên phải làm.

Tháo móc giữa đi thì không còn vòng nào như thế. Khi ấy chỉ còn $x-y=0$ và $x+y=0$, và cả hai ẩn đều phải bằng $0$. Lúc này cột nào cũng có phần tử trụ, và đáp số của Oliver là đáp số duy nhất.

## Cái mũ

Đến trưa, giáo sư treo mũ lên móc trái. Ông cất cả bữa trưa trong mũ, nên cái mũ nặng bằng hai quả cân. Bây giờ bên trái mang $x+2$ chứ không phải $x$, và hai điều kiện thành $(x+2)-y=0$ và $(x+2)+y+z=0$. Chuyển các số sang phải thì vế phải không còn là $0$ nữa:

$$x-y=-2,\qquad x+y+z=-2.$$

Hai bạn phải làm cho đòn đứng yên trở lại. Oliver buộc hai quả bóng vào cái mũ, và thế là đủ. Alice treo hai quả cân bên phải, bốn quả bóng ở giữa. Cách này cũng đúng.

![Hình 5. Hai cách giữ cái mũ. Lấy cách này trừ cách kia thì cái mũ biến mất.](figs/05-vi.svg)

| | Trái | Phải | Giữa | Mũ |
|---|---:|---:|---:|---|
| Alice | 0 | 2 | −4 | có |
| Oliver | −2 | 0 | 0 | có |
| Alice trừ Oliver | 2 | 2 | −4 | không |

Hãy nhìn hàng cuối. Lần nào cũng có cái mũ, nên trừ đi thì mũ mất. Phần còn lại là một cách treo cho chiếc đòn không treo mũ, và đúng là $(1;1;-2)$ lấy hai lần. Với hai nghiệm bất kỳ cũng phải như thế. Hai nghiệm có cùng một vế phải, mà một số trừ chính số ấy thì bằng $0$.

Từ đó ta có một quy tắc cho mọi hệ có nghiệm. Tìm *một* nghiệm, nghiệm nào cũng được. Rồi cộng vào đó tất cả các nghiệm của hệ thuần nhất. Không nghiệm nào ra sai, vì vế phải chỉ cộng thêm $0$. Cũng không sót nghiệm nào, vì mọi nghiệm khác chỉ hơn kém nghiệm của ta một nghiệm thuần nhất. Với cái mũ, tất cả đáp số là

$$(-2;0;0)+t\,(1;1;-2).$$

Bây giờ ta cũng biết hướng trượt ở quầy bánh từ đâu ra. Giả sử hộp có một bánh táo và một bánh lê *không mất đồng nào*. Khi ấy ta có $x+y=0$, và nghiệm là $t(1;-1)$: bên này tăng bao nhiêu thì bên kia giảm bấy nhiêu. Hộp nào có số bánh táo bằng số bánh lê thì đổi giá kiểu ấy, giá cả hộp vẫn y nguyên. Cộng những thay đổi ấy vào bảng giá $(5;5)$ thì được mọi bảng giá.

![Hình 6. Đường thẳng ứng với hộp giá 0 đồng đi qua gốc tọa độ. Dời đường ấy theo mũi tên (5; 5) thì được đường thẳng ứng với hộp giá 10 đồng.](figs/06-vi.svg)

## Ngọn lửa không làm mất thứ gì

Giáo sư đun nước pha trà trên một ngọn lửa ga nhỏ, và bảo rằng ngọn lửa cũng đang giải một hệ như thế. Khí ga ấy là methane. Hạt nhỏ nhất của khí này, gọi là phân tử, có một nguyên tử carbon và bốn nguyên tử hydrogen. Trong không khí có oxygen, cứ hai nguyên tử đi thành một cặp. Ngọn lửa biến chúng thành hai thứ mới: carbon dioxide, gồm một carbon và hai oxygen, và nước, gồm hai hydrogen và một oxygen.

Lửa xếp lại các nguyên tử, nhưng không sinh thêm và không làm mất nguyên tử nào. Giả sử $a$ phân tử methane và $b$ cặp oxygen cháy thành $c$ phân tử carbon dioxide và $d$ phân tử nước. Với mỗi loại nguyên tử, số đi vào trừ số đi ra phải bằng $0$:

| Nguyên tử | Vào | Ra | Phương trình |
|---|---:|---:|---|
| Carbon | $a$ | $c$ | $a-c=0$ |
| Hydrogen | $4a$ | $2d$ | $4a-2d=0$ |
| Oxygen | $2b$ | $2c+d$ | $2b-2c-d=0$ |

Có bốn ẩn và ba phương trình, nên ngoài nghiệm tầm thường phải còn nghiệm khác. (Nghiệm tầm thường là ngọn lửa đã tắt.) Ta chọn $a=1$ thì các phương trình định luôn phần còn lại: $c=1$, $d=2$ và $b=2$. Vậy chỉ có một ẩn tự do, và mọi nghiệm khác đều là bội của $(1;2;1;2)$. Vì thế nhà hóa học chỉ cần viết một công thức, dùng cho lửa nhỏ hay lửa to đều được.

![Hình 7. Một methane và hai cặp oxygen cho một carbon dioxide và hai phân tử nước. Loại nguyên tử nào cũng có số lượng bằng nhau ở hai bên.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ hệ có vế phải bằng 0 đến mọi nghiệm của một hệ bất kỳ.](figs/08-vi.svg)

::: {.verse}
**Cái mũ và chiếc đòn**

| Mũ treo, giữ được một lần,
| Cách nào cũng được, chẳng cần khéo tay.
| Lấy thêm cách khác về đây,
| Đem trừ cách trước, mũ bay mất rồi.
| Còn cân với bóng mấy đôi,
| Treo lên đòn trống, đòn ngồi lặng im.
| Bộ này khỏi phải đi tìm,
| Cộng vào cách cũ, cứ thêm mặc lòng.
:::

"Muốn lấy mấy lần cũng được" là quy tắc của các con số, còn Oliver thì muốn thấy tận mắt. Giáo sư lấy lại mũ, và chiếc đòn lại trống không. Oliver treo bốn mươi quả cân bên trái, bốn mươi quả bên phải, rồi buộc tám mươi quả bóng vào móc giữa, chung một sợi dây với quả bóng lớn. Hai phương trình đều đúng cả, nhưng sợi dây thì mảnh. Dây đứt đánh phựt một tiếng nhỏ. Tám mươi quả bóng nhỏ cùng quả bóng lớn bay qua tường, về phía thành phố, còn chiếc đòn nằm xuống giữa luống xà lách cùng toàn bộ đống sắt.

Giáo sư nhìn theo chùm bóng một lúc lâu. "Phương trình chỉ hứa là các thứ triệt tiêu nhau," ông nói. "Còn sợi dây thì có ai hứa gì đâu."

Còn Alice nghĩ đến cái vòng đi về đúng chỗ xuất phát. Trên giấy, đó là một vòng mũi tên mà cộng lại bằng $0$. Ngoài đời, liệu có thứ gì cứ chạy vòng quanh như thế mà người đứng ngoài không hề hay biết?

## Bí mật toán học

> **Hệ thuần nhất** có dạng $A\mathbf x=\mathbf 0$. Hệ này luôn có **nghiệm tầm thường** $\mathbf x=\mathbf 0$.
>
> **Bội và tổng:** nếu $A\mathbf u=\mathbf 0$ và $A\mathbf v=\mathbf 0$ thì $A(s\mathbf u+t\mathbf v)=\mathbf 0$ với mọi số $s$ và $t$.
>
> **Khi nào có nghiệm khác?** Với $n$ ẩn và hạng $r$ thì có $n-r$ ẩn tự do, mỗi ẩn cho một **nghiệm đặc biệt**. Nếu $r=n$ thì chỉ có nghiệm tầm thường. Nếu số ẩn nhiều hơn số phương trình thì $r<n$.
>
> **Mọi nghiệm của $A\mathbf x=\mathbf b$:** nếu $\mathbf p$ là một nghiệm thì tất cả các nghiệm là
>
> $$\mathbf x=\mathbf p+\mathbf h,\qquad A\mathbf h=\mathbf 0.$$
>
> Thật vậy, nếu $\mathbf q$ cũng là nghiệm thì $A(\mathbf q-\mathbf p)=\mathbf b-\mathbf b=\mathbf 0$.

Chữ $\mathbf 0$ in đậm là một cột toàn số $0$. Chữ $\mathbf p$ là một nghiệm riêng, tức một cách giữ cái mũ, còn $\mathbf h$ là một nghiệm của hệ thuần nhất, tức một cách treo cho chiếc đòn không treo mũ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hệ thuần nhất | Chiếc đòn lơ lửng phải đứng yên | Hỏi xem những gì triệt tiêu nhau |
| Nghiệm tầm thường | Ba cái móc trống | Đáp số lúc nào cũng có |
| Nghiệm khác 0 | Mỗi đầu một quả cân, ở giữa hai quả bóng | Tìm ra thay đổi không ai nhận thấy |
| Nghiệm đặc biệt | Mỗi ẩn tự do một cách treo | Dựng mọi nghiệm từ vài nghiệm |
| Nghiệm là bản chỉ đường | Vòng đi trở về chỗ xuất phát | Biết có một cột là thừa |
| Một nghiệm cộng mọi nghiệm thuần nhất | Trừ đi thì cái mũ biến mất | Có một nghiệm là tìm được tất cả |

## Thử nghĩ xem

1. Tìm mọi nghiệm của $2x+3y=0$. Phương trình $2x+3y=12$ có một nghiệm là $(3;2)$. Tìm tất cả các nghiệm còn lại.
2. Một hệ thuần nhất có năm ẩn và ba phương trình. Hệ có ít nhất bao nhiêu ẩn tự do? Có thể không có ẩn tự do nào không?
3. Nguyên tử hydrogen đi thành cặp, nguyên tử oxygen cũng vậy. Chúng cháy với nhau thành nước, mỗi phân tử nước có hai hydrogen và một oxygen. Cần bao nhiêu mỗi thứ?

::: {.answers}
**Lời giải.** 1. Nghiệm của phương trình đầu là $t(3;-2)$. Vậy nghiệm của phương trình sau là $(3;2)+t(3;-2)$. 2. Hạng nhiều nhất là $3$, nên có ít nhất $5-3=2$ ẩn tự do. Không thể không có ẩn nào. 3. Với $a$ cặp hydrogen, $b$ cặp oxygen và $c$ phân tử nước, ta có $2a-2c=0$ và $2b-c=0$. Đáp số nguyên nhỏ nhất là $a=2$, $b=1$, $c=2$.
:::

## Ghi chú lịch sử

**Chín đồng vàng và mười một đồng bạc.** Trong sách *Cửu chương toán thuật* của Trung Hoa có bài toán về hai chồng tiền. Chín đồng vàng nặng bằng mười một đồng bạc. Gọi $g$ và $s$ là sức nặng của một đồng vàng và một đồng bạc. Riêng câu ấy là một phương trình thuần nhất, $9g-11s=0$, và chỉ cho biết $g=11t$, $s=9t$ với một số $t$ nào đó. Sau đó người ta đổi một đồng ở chồng này lấy một đồng ở chồng kia, và chồng có nhiều vàng hóa ra nhẹ hơn $13$ đơn vị. Lúc này vế phải khác $0$, và chỉ còn một đáp số: đồng vàng nặng $35{,}75$ đơn vị, đồng bạc nặng $29{,}25$ đơn vị.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Nine Chapters on the Mathematical Art", MacTutor.*

**Tài sản và món nợ.** Ở Ấn Độ, khoảng 1400 năm trước, Brahmagupta đã đặt ra quy tắc tính với số $0$ và số âm. Số dương ông gọi là tài sản, số âm ông gọi là món nợ. Nợ trừ $0$ thì vẫn là nợ, ông viết, và $0$ trừ $0$ thì bằng $0$. Lấy $0$ chia cho $0$, ông cũng có quy tắc: bằng $0$. Ngày nay ta không nhận quy tắc này. Số $t$ nào cũng thỏa mãn $0\cdot t=0$, nên phép chia $0$ cho $0$ chẳng có đáp số duy nhất.

*Nguồn: J. J. O'Connor và E. F. Robertson, "A history of Zero", MacTutor.*
