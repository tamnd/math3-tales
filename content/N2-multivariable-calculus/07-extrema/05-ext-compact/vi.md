---
title: Đừng quên hàng rào
form: 2
quote: "Tôi đã ngắm cái cổng từ cả hai phía. Vẫn là một cái cổng, chỉ khác là phía bên kia có cỏ ba lá."
by: "Một con dê, tâm sự với cọc rào"
---

Dê không hỏi ý kiến ai. Muốn đứng cao hơn thì nó leo, leo đến hết chỗ leo thì nó đứng lại và nhìn người ta từ trên xuống.

Con dê trong truyện này sống trên một đồng cỏ tròn cạnh Nhà Gỗ Tròn, quanh đồng cỏ có hàng rào. Người trông nom nó là bác giữ nhà gỗ, và bác có hai điều muốn biết. Một là chỗ thấp nhất của đồng cỏ ở đâu để đặt máng nước, vì đằng nào nước cũng chảy về đó. Hai là buổi tối con dê đứng ở đâu để bác ra dắt về, khỏi phải xách đèn đi hết cả vòng rào.

Tóm lại, bác cần tìm chỗ thấp nhất và chỗ cao nhất. Alice và Oliver mấy hôm nay học được bao nhiêu điều về tấm ván nằm ngang, nên hai bạn tưởng việc này sẽ xong trước bữa sáng.

::: {.verse}
**Con dê**

| Chỗ nằm ngang ở dưới sâu,
| Dê không thèm ngó, ngẩng đầu leo lên.
| Hàng rào chắn lối kề bên,
| Cằm dê gác tạm phía trên thanh rào.
| Ngoài kia đất vẫn dốc cao,
| Trong rào thì chẳng chỗ nào hơn đây.
:::

## Một tấm ván nằm ngang

Hai bạn lấy điểm giữa đồng cỏ làm gốc, đo $x$ về phía đông và $y$ về phía bắc, đơn vị là $100$ mét. Hàng rào là đường tròn bán kính $1$. Còn độ cao thì lấy đơn vị là $10$ mét, điểm giữa có độ cao $0$. Mặt đất theo công thức

$$f(x,y)=x^2+2y^2-x.$$

| Nơi đứng | điểm giữa | rào phía đông | rào phía bắc | rào phía tây | rào phía nam |
|---|---:|---:|---:|---:|---:|
| $(x;\ y)$ | $(0;\ 0)$ | $(1;\ 0)$ | $(0;\ 1)$ | $(-1;\ 0)$ | $(0;\ -1)$ |
| Độ cao | 0 | 0 | 2 | 2 | 2 |

Độ dốc về phía đông là $2x-1$, độ dốc về phía bắc là $4y$. Tấm ván chỉ nằm ngang ở nơi cả hai cùng bằng $0$, tức là ở $x=\frac12$, $y=0$. Độ cao ở đó là $\frac14-\frac12=-\frac14$, thấp hơn điểm giữa hai mét rưỡi.

Đó có phải chỗ thấp nhất không? Ta viết độ cao theo cách khác:

$$f(x,y)=\bigl(x-\tfrac12\bigr)^2+2y^2-\tfrac14.$$

Hai bình phương không bao giờ âm, nên không nơi nào có độ cao dưới $-\frac14$. Thế là máng nước đã có chỗ.

![Hình 1. Đồng cỏ tròn trên bản đồ và trong không gian. Màu xanh là thấp, màu cam là cao. Tấm ván chỉ nằm ngang ở chấm xanh.](figs/01-vi.svg)

Còn chỗ cao nhất? Ở chỗ cao nhất, tấm ván phải nằm ngang. Đó là quy tắc của truyện thứ nhất. Mà cả đồng cỏ chỉ có một nơi ván nằm ngang, nơi ấy lại dành cho máng nước mất rồi. Oliver rút ra kết luận, viết lên mẩu giấy mấy chữ "không có chỗ cao nhất" và ghim vào hàng rào cho bác giữ nhà gỗ.

Con dê ăn mẩu giấy. Ăn xong, nó ra đứng ở chỗ cao nhất.

## Hàng rào có danh sách riêng

Con dê đọc quy tắc kỹ hơn Oliver. Quy tắc của truyện thứ nhất có một điều kiện: quanh nơi ấy, phía nào cũng phải còn đất. Có thế người ta mới lùi một chút, tiến một chút được, và từ đó mới biết chẳng còn độ dốc nào. Ở sát hàng rào thì lùi được mà không tiến được. Đất ở đấy muốn dốc bao nhiêu cũng được, và vẫn có thể là chỗ cao nhất.

Vậy chỗ cao nhất hay thấp nhất có thể nấp ở ba nơi. Nó ở phía trong hàng rào, và tấm ván nằm ngang. Hoặc nó ở phía trong, nhưng đất ở đó không có tấm ván nào, như trên chóp lều. Hoặc nó nằm ngay trên hàng rào. Không có nơi thứ tư, vì ở phía trong mà có tấm ván nghiêng thì một bên luôn có chỗ cao hơn, bên kia luôn có chỗ thấp hơn.

Danh sách thứ nhất có một mục là chỗ đặt máng nước. Danh sách thứ hai ở đây bỏ trống, vì công thức này nơi nào cũng có độ dốc, và độ dốc thay đổi không có bước nhảy. Danh sách thứ ba là chính hàng rào, với vô số chỗ. Nhưng đi trên hàng rào thì một chữ là đủ. Ở đó $x^2+y^2=1$, nên nếu gọi $c$ là giá trị của $x$ thì $y^2=1-c^2$, và độ cao là

$$c^2+2(1-c^2)-c=2-c^2-c.$$

| Giá trị $c$ của $x$ | $-1$ | $-\frac12$ | $0$ | $\frac12$ | $1$ |
|---|---:|---:|---:|---:|---:|
| Độ cao trên hàng rào | 2 | 2,25 | 2 | 1,25 | 0 |

Đây là một bài toán của cuốn sách một biến. Độ dốc của $2-c^2-c$ là $-2c-1$, bằng $0$ khi $c=-\frac12$, và ở đó độ cao là $\frac94=2{,}25$. Chữ $c$ còn có hai đầu mút là $-1$ và $1$. Hai đầu mút cũng phải xem, cùng một lý do như khi xem hàng rào. Độ cao ở đó là $2$ và $0$.

![Hình 2. Đi một vòng dọc hàng rào, bắt đầu từ phía đông. Đất lên đến cùng một độ cao hai lần.](figs/02-vi.svg)

Ứng với $c=-\frac12$ có hai chỗ, vì $y^2=\frac34$ khi $y=\frac{\sqrt3}2$ và cả khi $y=-\frac{\sqrt3}2$, tức là khoảng $0{,}87$ về phía bắc hoặc về phía nam. Cả ba danh sách đã có đủ, chỉ còn việc so sánh.

| Ứng viên | Thuộc danh sách nào | Độ cao |
|---|---|---:|
| $(\frac12;\ 0)$ | ván nằm ngang | $-\frac14$ |
| $(1;\ 0)$ | hàng rào, đầu mút của $c$ | $0$ |
| $(-1;\ 0)$ | hàng rào, đầu mút của $c$ | $2$ |
| $(-\frac12;\ \frac{\sqrt3}2)$ và $(-\frac12;\ -\frac{\sqrt3}2)$ | hàng rào | $\frac94$ |

Chỗ thấp nhất là nơi đặt máng nước. Chỗ cao nhất thì có hai, đều nằm trên hàng rào và đều cao hơn điểm giữa $22{,}5$ mét. Con dê đã chọn chỗ phía bắc.

Giáo sư Abel vốn cẩn thận, muốn thử luôn cả độ cong ở chỗ con dê. Hai độ cong ấy là $2$ và $4$, như ở khắp đồng cỏ, và ông suýt nữa thì tuyên bố con dê đang đứng trong một chỗ trũng. Nhưng chỉ ở nơi ván nằm ngang người ta mới hỏi đến độ cong. Còn khi so sánh thì không ai cần đến chúng. Số lớn nhất trong bảng là số lớn nhất, đất quanh đó ra sao cũng vậy.

## Cằm gác lên hàng rào

Dưới chân con dê, tấm ván nằm thế nào? Độ dốc về phía đông là $2\cdot(-\frac12)-1=-2$, độ dốc về phía bắc là $4\cdot\frac{\sqrt3}2=2\sqrt3$, khoảng $3{,}46$. Vậy mũi tên chỉ hướng lên dốc nhất là $(-2;\ 2\sqrt3)$. Nó bằng bốn lần quãng đường từ điểm giữa đến con dê, $(-\frac12;\ \frac{\sqrt3}2)$, nên nó chỉ thẳng ra ngoài, vuông góc với hàng rào.

Điều này không phải ngẫu nhiên. Nếu mũi tên hơi ngả về một bên thì cứ men theo hàng rào về bên ấy là lên cao hơn. Ở chỗ cao nhất của hàng rào, mũi tên không được còn chút nào hướng dọc theo rào. Phần còn lại chỉ hướng ra ngoài, và con dê cũng vậy: nó gác cằm lên thanh rào trên cùng. Đến Chương 9, hình ảnh này sẽ thành hẳn một phương pháp.

![Hình 3. Bên trái: đường mức của độ cao 2,25 chạm vào hàng rào, còn mũi tên chỉ ra ngoài. Bên phải: vẫn đường đi từ điểm giữa đến con dê, nhìn từ bên cạnh.](figs/03-vi.svg)

## Có chắc là có chỗ cao nhất không?

Cách so sánh còn một lỗ hổng. Nó tìm ra chỗ cao nhất, nếu có chỗ ấy. Nếu không có, bảng vẫn có một số lớn nhất, nhưng số ấy chẳng nói lên điều gì. Vậy trước khi so sánh, ta cần một lý do để tin rằng chỗ cao nhất có thật.

Vẽ một hình vuông bao quanh đồng cỏ rồi chia nó làm bốn phần bằng nhau. Trong ít nhất một phần, đất lên cao chẳng kém nơi nào: với mỗi chỗ trên đồng cỏ, phần ấy đều có một chỗ không thấp hơn. Thử giả sử cả bốn phần đều không được như thế. Khi ấy với mỗi phần sẽ có một chỗ cao hơn toàn bộ phần đó. Lấy chỗ cao nhất trong bốn chỗ này. Bản thân nó phải nằm trong một phần nào đó, thế thì nó phải cao hơn chính nó.

Bây giờ lại chia phần tốt ấy làm bốn, rồi chia nữa, chia mãi. Các hình vuông co lại về một điểm duy nhất. Điểm này thuộc đồng cỏ, vì gần nó bao nhiêu cũng có đất của đồng cỏ, mà bờ rào cũng được tính là đồng cỏ. Và không nơi nào cao hơn nó. Nếu có nơi cao hơn, thì đất ở sát điểm của ta vẫn còn thấp hơn nơi kia, vì độ cao không có bước nhảy. Nhưng các hình vuông nhỏ ở sát điểm ấy lại có đất lên cao chẳng kém nơi nào. Hai điều này không thể cùng đúng.

Lập luận trên đã dùng ba điều. Đồng cỏ không kéo dài mãi, nên nằm gọn trong một hình vuông: nó **bị chặn**. Bờ của nó thuộc về nó: nó là tập **đóng**. Và độ cao không có bước nhảy: nó **liên tục**. Một tập đóng và bị chặn gọi là **tập compact**. Vậy trên một tập compact, một độ cao liên tục có chỗ cao nhất, và tương tự cũng có chỗ thấp nhất. Đường tròn trong truyện thứ hai cũng là tập compact, nhờ thế mới có một hướng mà cái bát gỗ lên chậm nhất.

Bỏ đi một trong ba điều thì có thể hỏng việc. Hãy đi từ điểm giữa qua chỗ con dê, đi xa gấp $s$ lần quãng ấy. Khi đó $x=-\frac s2$, $y^2=\frac34s^2$, và độ cao là $\frac74s^2+\frac s2$.

| $s$ | 0,9 | 0,99 | 0,999 | 1 |
|---|---:|---:|---:|---:|
| Độ cao, đã làm tròn | 1,87 | 2,21 | 2,246 | 2,25 |

Không có hàng rào thì cứ quá $1$ mà đi, càng đi càng cao, chẳng có chỗ nào cao nhất. Nếu có rào nhưng đường rào không được tính là đồng cỏ, con dê muốn gần $2{,}25$ bao nhiêu cũng được, mà đứng ở đâu thì vẫn có chỗ cao hơn. Còn nếu có người đào một con mương đúng dọc theo hàng rào, con dê lên gần đến $2{,}25$ rồi rơi xuống mương.

![Hình 4. Ba mặt đất không có chỗ cao nhất. Vòng tròn rỗng không thuộc mặt đất.](figs/04-vi.svg)

## Khi chẳng ai dựng rào

Ba điều kiện ấy là đủ, nhưng không phải lúc nào cũng cần. Dỡ hàng rào đi, chỗ thấp nhất vẫn là nơi đặt máng nước. Có thể thấy điều đó mà không cần mẹo viết thành hai bình phương, và lý do này dùng được cho nhiều mặt đất khác.

Vẽ đường tròn bán kính $1$ quanh điểm $(\frac12;\ 0)$. Ở ngoài đường tròn, $(x-\frac12)^2+y^2$ lớn hơn $1$, nên độ cao lớn hơn $1-\frac14=\frac34$. Hình tròn bên trong, kể cả đường biên, là tập compact, nên trong đó có chỗ thấp nhất. Chỗ ấy không cao hơn $0$, vì điểm giữa đồng cỏ nằm trong hình tròn và có độ cao $0$. Ở ngoài thì nơi nào cũng cao hơn $\frac34$. Vậy chỗ thấp nhất của hình tròn cũng là chỗ thấp nhất của cả vùng đất mênh mông, và chẳng có hàng rào nào để nó nằm lên. Nó phải ở nơi ván nằm ngang, mà nơi ấy chỉ có một.

![Hình 5. Một đường tròn tự mình vẽ ra làm thay được hàng rào. Ở vùng tô màu bên ngoài, không đâu thấp hơn 0,75.](figs/05-vi.svg)

Được thế là nhờ ngoài kia đất lên cao theo mọi hướng. Một hàm gọi là **hàm cưỡng bức** nếu với mỗi độ cao $M$ đều có một đường tròn mà ở ngoài nó chỗ nào cũng cao hơn $M$. Hàm cưỡng bức liên tục thì luôn có chỗ thấp nhất. Lúc ấy, thay cho hàng rào, ta dùng đường tròn ứng với một độ cao có thật ở đâu đó trên mặt đất. Bản đồ quanh nhà gỗ không phải hàm cưỡng bức, vì đi mãi về phía đông thì đất xuống mãi.

## Con đường đã đi

![Hình 6. Ba danh sách và một lần so sánh.](figs/06-vi.svg)

Từ hôm ấy, tối nào bác giữ nhà gỗ cũng đi thẳng đến chỗ con dê, và con dê có vẻ hơi phật ý. Để tạ lỗi, bác hứa làm cho nó một mái che. Mái sẽ gác lên chín cây cọc phía sau nhà, nơi tuyết nằm đến tận tháng Sáu, mà mỗi cọc lại cao một kiểu. Ba cọc thì dễ. Nhưng một tấm ván phẳng chạm đủ cả chín cọc thì không có, còn ván chạm được vài cọc thì vô số. Alice nghĩ đến con dê. Trong ngần ấy tấm ván phải có một tấm tốt nhất chứ. Có chắc là có không? Và một tấm ván phải làm thế nào để ở gần chín cây cọc cùng một lúc?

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
| Hàng rào | Một chữ đi hết vòng | Đưa hai ẩn về một ẩn |
| Tập compact | Kể cả bờ, và nằm gọn trong hình vuông | Biết chắc là có chỗ cao nhất |
| Mũi tên ở chỗ cao nhất | Cằm dê gác lên thanh rào | Thấy rằng ở đó ván có thể nghiêng |
| Hàm cưỡng bức | Xung quanh đất đều lên cao | Tìm chỗ thấp nhất khi không có rào |

## Thử nghĩ xem

1. Tìm giá trị lớn nhất và nhỏ nhất của $x+y$ trên hình tròn bán kính $1$, kể cả đường biên.
2. $x^2-y^2$ có phải hàm cưỡng bức không? Đi về phía đông thì nó tăng mãi.
3. Một đồng cỏ là hình chữ nhật $0\le x\le2$, $0\le y\le1$, có độ cao $x^2-2x+y^2$. Nó cao nhất ở đâu và thấp nhất ở đâu?

::: {.answers}
**Lời giải.** 1. Hai độ dốc là $1$ và $1$, nên không nơi nào ván nằm ngang. Trên hàng rào, mũi tên $(1;\ 1)$ phải chỉ thẳng ra ngoài hoặc thẳng vào trong. Điều đó xảy ra tại $(\frac{\sqrt2}2;\ \frac{\sqrt2}2)$ với giá trị $\sqrt2$, và tại điểm đối diện với giá trị $-\sqrt2$. 2. Không. Đi về phía bắc, giá trị là $-y^2$, giảm mãi. Hàm cưỡng bức phải tăng theo mọi hướng. 3. Độ cao là $(x-1)^2+y^2-1$. Nó nhỏ nhất tại $(1;\ 0)$, bằng $-1$, và chỗ này nằm trên hàng rào. Nó lớn nhất ở hai góc $(0;\ 1)$ và $(2;\ 1)$, bằng $1$.
:::

## Ghi chú lịch sử

**Giá trị nhỏ nhất chưa ai bảo đảm.** Trong luận án được xét vào tháng 12 năm 1851, Bernhard Riemann dùng một nguyên lý mà ông biết qua các bài giảng của Dirichlet. Nguyên lý ấy coi như đương nhiên rằng trong một loạt hàm nào đó luôn có một hàm làm cho một đại lượng nhỏ nhất. Về sau Karl Weierstrass chỉ ra rằng không có gì bảo đảm cho hàm nhỏ nhất ấy. Felix Klein kể rằng Riemann thừa nhận điều này, nhưng gọi nguyên lý kia là một công cụ tiện dụng có sẵn trong tay, và cho rằng các kết quả của mình vẫn đúng. Ở đây mỗi "chỗ đứng" là một hàm, và loại hàng rào thông thường không đủ cho chúng. Năm 1901, David Hilbert đưa ra dạng đúng của nguyên lý.

*Nguồn: MacTutor, "Georg Friedrich Bernhard Riemann".*
