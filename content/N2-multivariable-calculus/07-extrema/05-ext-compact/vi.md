---
title: Đừng quên hàng rào
form: 2
quote: "Tôi đã ngắm cái cổng từ cả hai phía. Vẫn là một cái cổng, chỉ khác là phía bên kia có cỏ ba lá."
by: "Một con dê, tâm sự với cọc rào"
---

Dê không hỏi ý kiến ai. Muốn đứng cao hơn thì nó leo, leo đến hết chỗ leo thì nó đứng lại và nhìn người ta từ trên xuống.

Con dê trong truyện này sống trên một bãi chăn tròn cạnh Nhà Gỗ Tròn, quanh bãi chăn có hàng rào. Người trông nom nó là bác giữ nhà gỗ, và bác có hai điều muốn biết. Một là chỗ thấp nhất của bãi chăn ở đâu để đặt máng nước, vì đằng nào nước cũng chảy về đó. Hai là chỗ cao nhất ở đâu, vì tối đến con dê sẽ đứng đấy, và bác khỏi phải xách đèn đi hết cả vòng rào mà tìm. Alice và Oliver tưởng việc này sẽ xong trước bữa sáng.

::: {.verse}
**Con dê**

| Chỗ nằm ngang ở dưới sâu,
| Tôi không thèm ngó, ngẩng đầu leo lên.
| Gặp rào, tôi phải đứng yên,
| Cằm tôi gác tạm phía trên thanh rào.
| Ngoài kia cỏ tốt biết bao,
| Trong rào thì chẳng nơi nào cao hơn.
:::

## Một tấm ván nằm ngang

Hai bạn lấy điểm giữa bãi chăn làm gốc, đo $x$ về phía đông và $y$ về phía bắc, đơn vị là $100$ mét. Hàng rào là đường tròn bán kính $1$. Còn độ cao thì lấy đơn vị là $10$ mét, điểm giữa có độ cao $0$. Mặt đất theo công thức

$$f(x,y)=x^2+2y^2-x.$$

| Nơi đứng | điểm giữa | rào phía đông | rào phía bắc | rào phía tây | rào phía nam |
|---|---:|---:|---:|---:|---:|
| $(x;\ y)$ | $(0;\ 0)$ | $(1;\ 0)$ | $(0;\ 1)$ | $(-1;\ 0)$ | $(0;\ -1)$ |
| Độ cao | 0 | 0 | 2 | 2 | 2 |

Độ dốc về phía đông là $2x-1$, độ dốc về phía bắc là $4y$. Tấm ván chỉ nằm ngang ở nơi cả hai cùng bằng $0$, tức là ở $x=\frac12$, $y=0$. Độ cao ở đó là $\frac14-\frac12=-\frac14$, thấp hơn điểm giữa hai mét rưỡi.

Đó có phải chỗ thấp nhất không? Ta viết độ cao theo cách khác:

$$f(x,y)=\bigl(x-\tfrac12\bigr)^2+2y^2-\tfrac14.$$

Hai bình phương không bao giờ âm, nên không nơi nào có độ cao dưới $-\frac14$. Thế là máng nước đã có chỗ.

![Hình 1. Bãi chăn tròn trên bản đồ và trong không gian. Màu xanh là thấp, màu cam là cao. Tấm ván chỉ nằm ngang ở chấm xanh.](figs/01-vi.svg)

Còn chỗ cao nhất? Ở chỗ cao nhất, tấm ván phải nằm ngang. Đó là quy tắc của truyện thứ nhất. Mà cả bãi chăn chỉ có một nơi ván nằm ngang, nơi ấy lại dành cho máng nước mất rồi. Oliver rút ra kết luận, viết lên mẩu giấy mấy chữ "không có chỗ cao nhất" và ghim vào hàng rào cho bác giữ nhà gỗ.

Con dê ăn mẩu giấy. Ăn xong, nó ra đứng ở chỗ cao nhất.

## Hàng rào có danh sách riêng

Con dê đọc quy tắc kỹ hơn Oliver. Quy tắc của truyện thứ nhất có một điều kiện: quanh nơi ấy, phía nào cũng phải còn đất. Có thế người ta mới lùi một chút, tiến một chút được, và từ đó mới biết chẳng còn độ dốc nào. Ở sát hàng rào thì lùi được mà không tiến được. Đất ở đấy muốn dốc bao nhiêu cũng được, và vẫn có thể là chỗ cao nhất.

Vậy chỗ cao nhất hay thấp nhất có thể nấp ở ba nơi. Một là ở phía trong hàng rào, nơi ván nằm ngang. Hai là ở phía trong, nơi không đặt được tấm ván nào, như trên chóp lều. Ba là ngay trên hàng rào. Không có nơi thứ tư, vì ở phía trong mà có tấm ván nghiêng thì một bên luôn có chỗ cao hơn, bên kia luôn có chỗ thấp hơn.

Danh sách thứ nhất có một mục là chỗ đặt máng nước. Danh sách thứ hai ở đây bỏ trống, vì mặt đất này nơi nào cũng trơn. Danh sách thứ ba là chính hàng rào, với vô số chỗ. Nhưng đi trên hàng rào thì một ẩn là đủ. Ở đó $x^2+y^2=1$, nên nếu gọi $c$ là giá trị của $x$ thì $y^2=1-c^2$, và độ cao là

$$c^2+2(1-c^2)-c=2-c^2-c.$$

| Giá trị $c$ của $x$ | $-1$ | $-\frac12$ | $0$ | $\frac12$ | $1$ |
|---|---:|---:|---:|---:|---:|
| Độ cao trên hàng rào | 2 | 2,25 | 2 | 1,25 | 0 |

Đây là bài toán một biến quen thuộc. Độ dốc của $2-c^2-c$ là $-2c-1$, bằng $0$ khi $c=-\frac12$, và ở đó độ cao là $\frac94=2{,}25$. Ẩn $c$ còn có hai đầu mút là $-1$ và $1$. Hai đầu mút cũng phải xem, lý do giống hệt như với hàng rào. Độ cao ở đó là $2$ và $0$.

![Hình 2. Đi một vòng dọc hàng rào, bắt đầu từ phía đông. Đất lên đến cùng một độ cao hai lần.](figs/02-vi.svg)

Ứng với $c=-\frac12$ có hai chỗ, vì $y^2=\frac34$ khi $y=\frac{\sqrt3}2$ và cả khi $y=-\frac{\sqrt3}2$, tức là khoảng $0{,}87$ về phía bắc hoặc về phía nam. Giờ chỉ còn việc so sánh.

| Ứng viên | Thuộc danh sách nào | Độ cao |
|---|---|---:|
| $(\frac12;\ 0)$ | ván nằm ngang | $-\frac14$ |
| $(1;\ 0)$ | hàng rào, đầu mút của $c$ | $0$ |
| $(-1;\ 0)$ | hàng rào, đầu mút của $c$ | $2$ |
| $(-\frac12;\ \frac{\sqrt3}2)$ và $(-\frac12;\ -\frac{\sqrt3}2)$ | hàng rào | $\frac94$ |

Chỗ thấp nhất là nơi đặt máng nước. Chỗ cao nhất thì có hai, đều nằm trên hàng rào và đều cao hơn điểm giữa $22{,}5$ mét. Con dê đã chọn chỗ phía bắc.

Giáo sư Abel muốn thử luôn cả độ cong ở chỗ con dê. Hai độ cong ấy là $2$ và $4$, như ở khắp bãi chăn, và ông suýt nữa thì tuyên bố con dê đang đứng trong một chỗ trũng. Nhưng chỉ ở nơi ván nằm ngang người ta mới hỏi đến độ cong. Còn khi so sánh thì không ai cần đến chúng.

## Cằm gác lên hàng rào

Dưới chân con dê, tấm ván nằm thế nào? Độ dốc về phía đông là $2\cdot(-\frac12)-1=-2$, độ dốc về phía bắc là $4\cdot\frac{\sqrt3}2=2\sqrt3$, khoảng $3{,}46$. Vậy mũi tên chỉ hướng lên dốc nhất là $(-2;\ 2\sqrt3)$. Nó gấp bốn lần mũi tên đi từ điểm giữa đến con dê, $(-\frac12;\ \frac{\sqrt3}2)$, nên nó chỉ thẳng ra ngoài, vuông góc với hàng rào.

Điều này không phải ngẫu nhiên. Nếu mũi tên hơi ngả về một bên thì cứ men theo hàng rào về bên ấy là lên cao hơn. Vậy ở chỗ cao nhất, phần mũi tên dọc theo rào phải bằng $0$, và mũi tên vuông góc với rào. Nó cũng không thể chỉ vào trong, vì bên trong còn đất, và bước một bước vào đó sẽ lên cao hơn. Chỉ còn hướng ra ngoài, và con dê cũng nhìn về hướng ấy: nó gác cằm lên thanh rào trên cùng. Đến Chương 9, hình ảnh này sẽ thành hẳn một phương pháp.

![Hình 3. Bên trái: đường mức của độ cao 2,25 chạm vào hàng rào, còn mũi tên chỉ ra ngoài. Bên phải: vẫn đường đi từ điểm giữa đến con dê, nhìn từ bên cạnh.](figs/03-vi.svg)

## Có chắc là có chỗ cao nhất không?

Cách so sánh còn một lỗ hổng. Nếu không có chỗ cao nhất thì bảng vẫn có một số lớn nhất, nhưng số ấy chẳng nói lên điều gì. Vậy trước hết ta cần một lý do để tin rằng chỗ cao nhất có thật.

Vẽ một hình vuông bao quanh bãi chăn rồi chia nó làm bốn phần bằng nhau. Ta gọi một phần là *phần tốt* nếu nó không thua cả bãi chăn: lấy bất cứ chỗ nào của bãi chăn, trong phần ấy cũng có một chỗ không thấp hơn. Ở Hình 4, hai phần phía tây là phần tốt, vì đất ở đó lên tới $2{,}25$, còn hai phần phía đông chỉ lên tới $2$.

![Hình 4. Số ghi trong mỗi phần là độ cao lớn nhất ở phần ấy. Chia phần tốt làm bốn thì lại có một phần nhỏ tốt, và cứ thế mãi.](figs/04-vi.svg)

Bao giờ cũng có ít nhất một phần tốt, dù chưa ai biết chỗ cao nhất ở đâu. Thử giả sử không phần nào tốt. Khi ấy bãi chăn có một chỗ $A$ cao hơn mọi chỗ của phần tây bắc. Với ba phần kia cũng có những chỗ như thế, gọi là $B$, $C$ và $D$. Lấy chỗ cao nhất trong bốn chỗ này. Nó nằm trong một phần nào đó. Nhưng chỗ đã tìm được cho phần ấy lại cao hơn mọi chỗ của phần, nên cao hơn cả chỗ cao nhất trong bốn chỗ. Không thể như thế được.

Bây giờ chia phần tốt ấy cũng theo cách này. Một trong bốn phần nhỏ không thua phần tốt, nên cũng không thua cả bãi chăn. Lại chia phần nhỏ ấy, và chia mãi. Các hình vuông co về một điểm duy nhất $P$. Điểm này thuộc bãi chăn, vì sát nó, gần đến mấy, cũng có đất của bãi chăn, mà bờ rào cũng được tính là bãi chăn.

Liệu có chỗ $Q$ nào cao hơn $P$ không? Độ cao không có bước nhảy, nên mọi chỗ ở thật sát $P$ vẫn còn thấp hơn $Q$. Nhưng một trong các hình vuông nhỏ của ta cũng nằm thật sát $P$, mà trong đó lại có một chỗ không thấp hơn $Q$. Hai điều này không thể cùng đúng. Vậy $P$ là chỗ cao nhất.

Lập luận trên đã dùng ba điều. Bãi chăn không kéo dài mãi mà nằm gọn trong một hình vuông: nó là tập **bị chặn**. Bờ rào cũng thuộc bãi chăn: nó là tập **đóng**. Và độ cao không có bước nhảy: độ cao là hàm **liên tục**. Một tập đóng và bị chặn gọi là **tập compact**. Vậy trên một tập compact, một độ cao liên tục bao giờ cũng có chỗ cao nhất, và tương tự cũng có chỗ thấp nhất. Đường tròn trong truyện thứ hai cũng là tập compact, nhờ thế mới có một hướng mà cái bát gỗ lên chậm nhất.

Bỏ đi một trong ba điều thì có thể hỏng việc. Hãy đi từ điểm giữa qua chỗ con dê, đi xa gấp $s$ lần quãng ấy. Khi đó $x=-\frac s2$, $y^2=\frac34s^2$, và độ cao là $\frac74s^2+\frac s2$.

| $s$ | 0,9 | 0,99 | 0,999 | 1 |
|---|---:|---:|---:|---:|
| Độ cao, đã làm tròn | 1,87 | 2,21 | 2,246 | 2,25 |

Không có hàng rào thì cứ quá $1$ mà đi, càng đi càng cao. Nếu có rào nhưng đường rào không được tính là bãi chăn, thì đứng ở đâu cũng vẫn còn chỗ cao hơn, gần $2{,}25$ hơn. Còn nếu có người đào một con mương đúng dọc theo hàng rào, con dê lên gần đến $2{,}25$ rồi rơi xuống mương.

![Hình 5. Ba mặt đất không có chỗ cao nhất. Vòng tròn rỗng không thuộc mặt đất.](figs/05-vi.svg)

## Khi chẳng ai dựng rào

Ba điều kiện ấy là đủ, nhưng không phải lúc nào cũng cần. Dỡ hàng rào đi, chỗ thấp nhất vẫn là nơi đặt máng nước. Có thể thấy điều đó mà không cần mẹo viết thành hai bình phương.

Vẽ đường tròn bán kính $1$ quanh điểm $(\frac12;\ 0)$. Ở ngoài đường tròn, $(x-\frac12)^2+y^2$ lớn hơn $1$, nên độ cao lớn hơn $1-\frac14=\frac34$. Hình tròn bên trong, kể cả đường biên, là tập compact, nên trong đó có chỗ thấp nhất. Chỗ ấy không cao hơn $0$, vì điểm giữa bãi chăn nằm trong hình tròn và có độ cao $0$. Ở ngoài thì nơi nào cũng cao hơn $\frac34$. Vậy chỗ thấp nhất của hình tròn cũng là chỗ thấp nhất của cả vùng đất mênh mông, mà ở đây không còn hàng rào nào cho nó nấp. Nó phải ở nơi ván nằm ngang, mà nơi ấy chỉ có một.

![Hình 6. Một đường tròn tự mình vẽ ra làm thay được hàng rào. Ở vùng tô màu bên ngoài, không đâu thấp hơn 0,75.](figs/06-vi.svg)

Được thế là nhờ ngoài kia chỗ nào đất cũng cao. Một hàm gọi là **hàm cưỡng bức**, có sách viết là hàm bức, nếu với mỗi độ cao $M$ đều có một đường tròn mà ở ngoài nó chỗ nào cũng cao hơn $M$. Hàm cưỡng bức liên tục thì luôn có chỗ thấp nhất. Ta lấy $M$ là độ cao của một chỗ có thật rồi vẽ đường tròn ứng với $M$ ấy. Chỗ thấp nhất phải ở trong đường tròn, như vừa rồi, khi điểm giữa cho độ cao $0$. Bản đồ quanh nhà gỗ không phải hàm cưỡng bức, vì đi mãi về phía đông thì đất xuống mãi.

## Con đường đã đi

![Hình 7. Ba danh sách và một lần so sánh.](figs/07-vi.svg)

Từ hôm ấy, tối nào bác giữ nhà gỗ cũng đi thẳng đến chỗ con dê, và con dê có vẻ hơi phật ý. Để tạ lỗi, bác hứa làm cho nó một mái che. Mái sẽ gác lên chín cây cọc phía sau nhà, nơi tuyết nằm đến tận tháng Sáu, mà mỗi cọc lại cao một kiểu. Không có tấm ván phẳng nào chạm đủ cả chín cọc. Nhưng trong mọi tấm ván phải có một tấm tốt nhất chứ. Có chắc là có không? Và một tấm ván phải làm thế nào để ở gần chín cây cọc cùng một lúc?

## Bí mật toán học

> **Sự tồn tại:** hàm liên tục trên một tập compact $K$ khác rỗng thì có giá trị lớn nhất và giá trị nhỏ nhất trên $K$. Trong $\mathbb R^n$, compact nghĩa là đóng và bị chặn.
>
> **Chúng nằm ở đâu:** ở một điểm trong của $K$ mà $\nabla f=\mathbf 0$, ở một điểm trong của $K$ mà $f$ không khả vi, hoặc trên biên của $K$.
>
> **Cách làm:** lập ba danh sách rồi so các giá trị. Số lớn nhất là giá trị lớn nhất trên $K$, số nhỏ nhất là giá trị nhỏ nhất. Không cần đến độ cong.
>
> **Hàm cưỡng bức:** với mỗi $M$ có một $R$ sao cho $f(\mathbf x)>M$ mỗi khi $\|\mathbf x\|>R$. Hàm cưỡng bức liên tục trên $\mathbb R^n$ có giá trị nhỏ nhất, và nếu $f$ khả vi thì giá trị ấy đạt được tại một điểm dừng.

$\nabla f$ là mũi tên ghép từ mọi độ dốc, còn $\mathbf 0$ là mũi tên gồm toàn số 0. $\|\mathbf x\|$ là khoảng cách từ điểm $\mathbf x$ đến gốc. **Biên** của $K$ là bờ của nó: quanh một điểm trên biên, hình cầu nào cũng chứa điểm thuộc $K$ và điểm không thuộc $K$. Một tập đóng chứa trọn biên của mình.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ba danh sách | Máng nước, chóp lều, hàng rào | Không bỏ sót ứng viên nào |
| Hàng rào | Một ẩn đi hết vòng | Đưa hai ẩn về một ẩn |
| Tập compact | Kể cả bờ, và nằm gọn trong hình vuông | Biết chắc là có chỗ cao nhất |
| Mũi tên ở chỗ cao nhất | Cằm dê gác lên thanh rào | Thấy rằng ở đó ván có thể nghiêng |
| Hàm cưỡng bức | Xung quanh đất đều lên cao | Tìm chỗ thấp nhất khi không có rào |

## Thử nghĩ xem

1. Tìm giá trị lớn nhất và nhỏ nhất của $x+y$ trên hình tròn bán kính $1$, kể cả đường biên.
2. $x^2-y^2$ có phải hàm cưỡng bức không? Đi về phía đông thì nó tăng mãi.
3. Một bãi chăn là hình chữ nhật $0\le x\le2$, $0\le y\le1$, có độ cao $x^2-2x+y^2$. Nó cao nhất ở đâu và thấp nhất ở đâu?

::: {.answers}
**Lời giải.** 1. Hai độ dốc là $1$ và $1$, nên không nơi nào ván nằm ngang. Ở chỗ cao nhất trên hàng rào, mũi tên $(1;\ 1)$ phải chỉ thẳng ra ngoài. Ở chỗ thấp nhất thì ngược lại, nó chỉ thẳng vào trong. Điều đó xảy ra tại $(\frac{\sqrt2}2;\ \frac{\sqrt2}2)$ với giá trị $\sqrt2$, và tại điểm đối diện với giá trị $-\sqrt2$. 2. Không. Đi về phía bắc, giá trị là $-y^2$, giảm mãi. Hàm cưỡng bức phải tăng theo mọi hướng. 3. Độ cao là $(x-1)^2+y^2-1$. Nó nhỏ nhất tại $(1;\ 0)$, bằng $-1$, và chỗ này có mặt trong hai danh sách: nó nằm trên hàng rào, mà ván ở đó cũng nằm ngang. Nó lớn nhất ở hai góc $(0;\ 1)$ và $(2;\ 1)$, bằng $1$.
:::

## Ghi chú lịch sử

**Giá trị nhỏ nhất chưa ai bảo đảm.** Trong luận án được xét vào tháng 12 năm 1851, Bernhard Riemann dùng một nguyên lý mà ông biết qua các bài giảng của Dirichlet. Nguyên lý ấy coi như đương nhiên rằng trong một loạt hàm nào đó luôn có một hàm làm cho một đại lượng nhỏ nhất. Về sau Karl Weierstrass chỉ ra rằng không có gì bảo đảm cho hàm nhỏ nhất ấy. Felix Klein kể rằng Riemann thừa nhận điều này, nhưng gọi nguyên lý kia là một công cụ tiện dụng có sẵn trong tay, và cho rằng các kết quả của mình vẫn đúng. Ở đây mỗi "chỗ đứng" là một hàm, và loại hàng rào thông thường không đủ cho chúng. Năm 1901, David Hilbert đưa ra dạng đúng của nguyên lý.

*Nguồn: MacTutor, "Georg Friedrich Bernhard Riemann".*
