---
title: Lưỡi dao đi về bắc
form: 2
quote: "Cắt kiểu gì cũng được, miễn là xong trước bữa trưa."
by: "Một cô đầu bếp đi ngang qua, tay cầm cái bát không"
---

Một con dao có tay cầm ở cả hai đầu thì phải hai người mới cắt được. Hai người ấy lại phải đồng lòng, mà Alice với Oliver thì không. Cô bé Alice muốn cắt đống tuyết trong căn phòng dài từ tường nam sang tường bắc. Oliver muốn cắt từ tường tây sang tường đông, vì làm thế thì ít lát hơn mà lát nào cũng dài hơn. Mỗi người kéo về một phía, và con dao đứng im trong tuyết như một hàng rào.

Ông bán sữa đứng xem. Ông bảo rằng có hẳn một định lý dành cho kiểu cãi nhau này, của một người Ý tên là Fubini, có điều ông quên mất định lý ấy đứng về phía ai. Đúng lúc đó Oliver phải gãi mũi nên buông tay, thế là Alice được cắt trước.

Căn phòng dài $2$ mét về phía đông và rộng $1$ mét về phía bắc. Tại mỗi chỗ $(x;\ y)$, tuyết cao

$$f(x,y)=1{,}2+0{,}4x-0{,}6y^2$$

mét. Như vậy, càng về đông tuyết càng cao lên một chút, còn về phía bắc thì mặt tuyết cong xuống.

![Hình 1. Tuyết trong căn phòng dài và bản đồ của phòng. Đường xanh là một nhát cắt của Alice, tại x = 1. Đường cam là một nhát cắt của Oliver, tại y = 0,5.](figs/01-vi.svg)

## Một lát cắt trên giấy

Hai bạn cắt tại $x=1$, thẳng về bắc, rồi dọn phần tuyết phía trước nhát cắt đi. Oliver chìa đĩa ra xin một lát thật dày. Nhưng Alice đâu cần thứ lát có thể bưng đi được. Cô áp một tờ giấy lớn vào vách tuyết và vẽ lại đường viền. Cạnh dưới dài $1$ mét, còn mép trên là đường cong $1{,}6-0{,}6y^2$.

Diện tích dưới một đường cong là một tích phân bình thường, tổng của những tấm ván mỏng, như ở tập trước. Ở đây $y$ chạy từ $0$ đến $1$, còn $x$ đứng yên tại chỗ của con dao:

$$A(1)=\int_0^1(1{,}6-0{,}6y^2)\,dy=1{,}6-0{,}2=1{,}4$$

Hình trên giấy rộng $1{,}4$ mét vuông. Tại một chỗ $x$ khác, mọi việc vẫn y như vậy, chỉ thay $1{,}6$ bằng $1{,}2+0{,}4x$:

$$A(x)=\int_0^1(1{,}2+0{,}4x-0{,}6y^2)\,dy=1+0{,}4x$$

| Cắt tại $x$ | 0 | 0,5 | 1 | 1,5 | 2 |
|---|---:|---:|---:|---:|---:|
| Diện tích $A(x)$, mét vuông | 1 | 1,2 | 1,4 | 1,6 | 1,8 |

![Hình 2. Ba mặt cắt theo hướng bắc, tại x = 0, x = 1 và x = 2. Bên phải là ba đường viền ấy trên giấy, kèm diện tích A(x).](figs/02-vi.svg)

"Đẹp lắm," ông bán sữa nói. "Nhưng mặt cắt thì chẳng có bề dày, nên chẳng chứa hạt tuyết nào. Tôi phải cộng bao nhiêu cái chẳng có gì mới ra được một căn phòng?"

Ông nói đúng, không thể cộng các mặt cắt với nhau. Ta cần hai mặt cắt với một ít tuyết ở giữa. Giữa mặt cắt tại $x=1$ và mặt cắt tại $x=1{,}1$ là một phiến tuyết dày $0{,}1$ mét. Một mặt của phiến có diện tích $1{,}4$, mặt kia là $1{,}44$, nên thể tích phiến nằm giữa $0{,}1\cdot1{,}4$ và $0{,}1\cdot1{,}44$. Diện tích nhân bề dày, với diện tích chỉ thay đổi chút ít: đó lại là một tấm ván mỏng, cao $A(x)$ và rộng $0{,}1$. Vậy thể tích căn phòng phải là diện tích dưới đường thẳng $A(x)$, từ $x=0$ đến $x=2$:

$$\int_0^2A(x)\,dx=\int_0^2(1+0{,}4x)\,dx=2+0{,}8=2{,}8$$

![Hình 3. Phía trên mỗi chỗ x là diện tích của mặt cắt tại chỗ ấy. Tấm ván màu cam là phiến tuyết giữa x = 1 và x = 1,1. Diện tích dưới cả đường thẳng là 2,8.](figs/03-vi.svg)

Một tích phân nằm trong một tích phân gọi là **tích phân lặp**, và người ta viết liền, không cần dấu ngoặc:

$$\int_0^2\int_0^1f(x,y)\,dy\,dx$$

Ta đọc từ trong ra ngoài. Chữ $dy$ ở trong đi với dấu $\int_0^1$ ở trong, và trong bước này $x$ là một số cố định, chỗ đặt dao. Sau đó $dx$ cộng các lát lại. Chỉ bằng hai dòng, hai bạn đã có con số mà năm mươi nghìn cái hộp cũng mới chỉ đến gần.

## Đến lượt Oliver

Những mặt cắt của Oliver trông khác hẳn. Mặt nào cũng dài $2$ mét, mép trên thẳng, và mặt ở phía nam lớn hơn mặt ở phía bắc. Liệu cậu có ra cùng một số không? Bạn cứ đoán trước khi đọc tiếp.

Tại chỗ $y$, mặt cắt của cậu có mép trên là $1{,}2+0{,}4x-0{,}6y^2$, nhưng lần này $x$ chạy còn $y$ đứng yên:

$$B(y)=\int_0^2(1{,}2+0{,}4x-0{,}6y^2)\,dx=3{,}2-1{,}2y^2$$

Diện tích của cậu là $3{,}2$ ở tường nam, $2{,}9$ ở giữa phòng và $2$ ở tường bắc. Cậu cộng các lát từ nam lên bắc:

$$\int_0^1(3{,}2-1{,}2y^2)\,dy=3{,}2-0{,}4=2{,}8$$

![Hình 4. Ba mặt cắt theo hướng đông, tại y = 0, y = 0,5 và y = 1, và đường cong diện tích của chúng. Diện tích dưới đường cong này cũng là 2,8.](figs/04-vi.svg)

Ông bán sữa ghi $2{,}8$ mét khối, tức là $280$ ly, và mừng vì hai người nói với ông cùng một con số. Alice thì chưa yên tâm. Đúng ở một phòng thì có khi chỉ là nhờ may. Vì sao phòng nào cũng phải như thế?

## Hỏi cái bảng

Cô quay lại với các hộp. Hãy kẻ một tấm lưới nhỏ, hai dải về đông và hai dải về bắc, rồi ghi vào mỗi ô thể tích của hộp dưới và của hộp trên.

| | $x$ từ $0$ đến $1$ | $x$ từ $1$ đến $2$ | Cộng theo hàng |
|---|---:|---:|---:|
| $y$ từ $\frac12$ đến $1$ | 0,300 và 0,725 | 0,500 và 0,925 | 0,800 và 1,650 |
| $y$ từ $0$ đến $\frac12$ | 0,525 và 0,800 | 0,725 và 1,000 | 1,250 và 1,800 |
| Cộng theo cột | 0,825 và 1,525 | 1,225 và 1,925 | 2,050 và 3,450 |

Nhìn vào cột đầu tiên. Đó là phiến tuyết từ $x=0$ đến $x=1$. Mỗi mặt cắt của Alice trong phiến này đi xuyên qua hai hộp dưới, và nằm gọn trong hai hộp trên. Phiến dày $1$ mét, nên các hộp có bao nhiêu mét khối thì mặt cắt của chúng có bấy nhiêu mét vuông. Vậy dù cô chọn $x$ nào trong phiến, diện tích $A(x)$ cũng không nhỏ hơn $0{,}825$ và không lớn hơn $1{,}525$. Dải này rộng $1$, nên phần diện tích dưới đường $A(x)$ trên dải cũng nằm giữa $0{,}825$ và $1{,}525$. Ở cột thứ hai, mọi thứ nằm giữa $1{,}225$ và $1{,}925$. Bây giờ cộng hai cột lại:

$$1\cdot0{,}825+1\cdot1{,}225=2{,}05\ \le\ \int_0^2A(x)\,dx\ \le\ 1\cdot1{,}525+1\cdot1{,}925=3{,}45$$

Hai con số này chính là tổng dưới và tổng trên của cả tấm lưới.

![Hình 5. Diện tích A(x) nằm giữa hai cột hộp. Trong mỗi dải, đường thẳng luôn ở phía trên bậc dưới và ở phía dưới bậc trên.](figs/05-vi.svg)

Mặt cắt của Oliver đi qua các hàng. Tổng của cậu bị kẹp giữa các tổng theo hàng, và các tổng này cũng cho $2{,}05$ và $3{,}45$, vì một cái bảng thì cộng theo hàng hay theo cột cũng ra cùng một số.

Bây giờ lấy những tấm lưới mỗi lúc một mịn hơn. Với lưới nào thì thể tích, tổng của Alice và tổng của Oliver cũng nằm giữa cùng hai số. Nếu $f$ khả tích, hai số ấy gần nhau bao nhiêu tùy ý. Không còn chỗ cho ba giá trị khác nhau, nên cả ba bằng nhau. Đó là **định lý Fubini**. Định lý đòi hai điều: $f$ khả tích, và mặt cắt nào cũng có diện tích. Với chiều cao liên tục, cả hai điều đều đúng.

Cuối cùng ông bán sữa cũng nhớ ra: định lý ấy đứng về phía cả hai.

::: {.verse}
**Hai người một con dao**

| Người đòi cắt về bắc,
| Người đòi cắt về đông.
| Kéo mãi dao vẫn mắc,
| Mồ hôi chảy thành sông.
|
| Thôi, cắt hai lượt nhé,
| Mỗi lượt ghi một tờ.
| Hai tờ cùng một số,
| Con mèo nhìn ngẩn ngơ.
:::

Lập luận này không chỉ đúng cho sàn hai hướng. Với ba hướng, ta cắt một khối thành phiến, cắt phiến thành thanh, cắt thanh thành mẩu nhỏ, và có ba tích phân lồng vào nhau. Tính theo thứ tự nào cũng được.

## Một món nợ cũ

Sau cánh cửa xanh, tuyết cao $e^{x+y}$ đêximét, và lúc ấy ta đành tin rằng thể tích là $(e-1)^2$. Bây giờ ta cắt được rồi. Vì $e^{x+y}=e^x\cdot e^y$, mặt cắt tại chỗ $x$ cho thấy đường cong $e^y$, chỉ có điều cao gấp $e^x$ lần. Mọi mặt cắt đều cùng một dáng, và diện tích cũng chỉ khác nhau đúng số lần ấy:

$$\int_0^1e^xe^y\,dy=e^x\int_0^1e^y\,dy=e^x(e-1)$$

Cộng các lát lại, ta được $(e-1)\cdot(e-1)\approx1{,}718^2\approx2{,}952$, đúng như đã hứa.

![Hình 6. Ba mặt cắt của căn phòng xanh. Mỗi đường cong là đường thấp nhất được kéo cao lên e mũ x lần.](figs/06-vi.svg)

Hễ chiều cao là tích của một hàm theo $x$ và một hàm theo $y$, trên một cái sàn hình chữ nhật, thì thể tích là tích của hai tích phân bình thường. Với chiều cao như $1+xy$ thì không được, vì các mặt cắt không cùng một dáng.

## Góc phòng mà thứ tự làm đổi kết quả

"Vậy cắt hướng nào cũng như nhau cả," Oliver nói và treo con dao lên đinh. Khoan đã. Đây là một đống tuyết nằm cạnh một cái hố, trên sàn $1$ nhân $1$:

$$f(x,y)=\frac{x^2-y^2}{(x^2+y^2)^2}$$

Ở phía đường chéo có $x$ lớn hơn là tuyết, ở phía kia là hố, và hố thì tính là âm. Mỗi chỗ trên đống tuyết có một chỗ đối xứng dưới hố:

| Chỗ | Chiều cao | Chỗ đối xứng | Chiều cao |
|---|---:|---|---:|
| $(0{,}5;\ 0)$ | 4 | $(0;\ 0{,}5)$ | $-4$ |
| $(0{,}2;\ 0{,}1)$ | 12 | $(0{,}1;\ 0{,}2)$ | $-12$ |
| $(0{,}1;\ 0)$ | 100 | $(0;\ 0{,}1)$ | $-100$ |

Alice cắt về phía bắc. Tại chỗ $x>0$, mặt cắt của cô có diện tích $\frac1{1+x^2}$. Bạn có thể kiểm tra: hàm $\frac y{x^2+y^2}$ có đạo hàm theo $y$ đúng bằng $f(x,y)$. Hàm ấy bằng $0$ tại $y=0$ và bằng $\frac1{x^2+1}$ tại $y=1$, và diện tích là hiệu của hai giá trị này. Mặt cắt nào của cô cũng có diện tích dương, và gộp lại chúng cho $\int_0^1\frac{dx}{1+x^2}=\frac\pi4\approx0{,}785$. Oliver cắt về phía đông. Cậu gặp đúng hình ảnh ấy trong gương, nên diện tích nào của cậu cũng âm, và gộp lại chúng cho $-\frac\pi4$. Cả hai người đều tính đúng.

![Hình 7. Bên trái: tuyết (xanh) ở phía dưới đường chéo, hố (cam) ở phía trên. Mỗi vành giữa hai cung nét đứt chứa 0,35 tuyết và 0,35 hố. Bên phải: diện tích các mặt cắt của Alice, ở phía trên chỗ x, và của Oliver, ở phía dưới chỗ y.](figs/07-vi.svg)

Chuyện rắc rối nấp trong góc. Lấy cái vành gồm những chỗ cách góc từ $\frac12$ đến $1$. Vành ấy chứa chừng $0{,}35$ mét khối tuyết (máy tính cộng các hộp nhỏ mà ra) và một cái hố cũng lớn chừng ấy. Bây giờ từ mỗi chỗ hãy đi nửa đường về phía góc, ta sẽ đến vành kế tiếp, từ $\frac14$ đến $\frac12$. Ở đó $x^2-y^2$ chỉ còn một phần tư, còn $(x^2+y^2)^2$ chỉ còn một phần mười sáu, nên tuyết cao gấp bốn. Chẳng hạn từ $(0{,}2;\ 0)$ về $(0{,}1;\ 0)$, chiều cao tăng từ $25$ lên $100$. Nhưng mọi độ dài trên sàn đều giảm một nửa, nên diện tích của vành chỉ còn một phần tư. Cao gấp bốn trên một phần tư sàn thì thể tích vẫn thế. Vậy vành nào cũng chứa đúng bằng vành trước.

Có vô số vành, nên tuyết nhiều vô hạn mà phần hố cũng nhiều vô hạn, và "vô hạn trừ vô hạn" thì ra số nào cũng được, tùy ta gặp các phần theo thứ tự nào. Gần góc, chiều cao không bị chặn, nên $f$ không khả tích, và định lý Fubini chưa hề hứa gì cả.

## Con đường đã đi

![Hình 8. Con đường từ một nhát cắt đến quy tắc cho cả hai hướng.](figs/08-vi.svg)

Ông bán sữa rất ưng con dao. Ông vác dao đi dọc hành lang đến cánh cửa kế tiếp, một cánh cửa thấp dưới gầm cầu thang, rồi dừng lại. Căn phòng này chỉ có ba góc. Cắt về phía bắc thì nhát đầu dài cả mét, còn nhát cuối chẳng dài chút nào. Nếu mỗi nhát cắt kết thúc ở một chỗ khác nhau thì phải viết gì ở tích phân bên trong?

## Bí mật toán học

> **Định lý Fubini:** cho $f$ khả tích trên $Q=[a;b]\times[c;d]$, và với mỗi $x$, mặt cắt $y\mapsto f(x,y)$ khả tích trên $[c;d]$. Khi đó
>
> $$\iint_Qf\,dA=\int_a^b\int_c^df(x,y)\,dy\,dx$$
>
> Nếu $f$ **liên tục**, ta còn được đổi thứ tự:
>
> $$\int_a^b\int_c^df(x,y)\,dy\,dx=\int_c^d\int_a^bf(x,y)\,dx\,dy$$
>
> **Tích của hai hàm:** nếu $g$ và $h$ liên tục thì
>
> $$\iint_Qg(x)\,h(y)\,dA=\int_a^bg(x)\,dx\cdot\int_c^dh(y)\,dy$$
>
> Với hình hộp có $n$ hướng cũng vậy, ta có $n$ tích phân theo thứ tự tùy ý.

Cách đọc các ký hiệu: $[a;b]\times[c;d]$ là cái sàn với $x$ từ $a$ đến $b$ và $y$ từ $c$ đến $d$. Mũi tên trong $y\mapsto f(x,y)$ nói rằng $y$ chạy còn $x$ đứng yên. Trong tích phân lặp, chữ $d$ ở trong đi với dấu tích phân ở trong, như những dấu ngoặc đã lược bớt. Số $A(x)$ trong truyện chính là tích phân bên trong.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Diện tích của một mặt cắt | Đường viền vẽ trên giấy | Giữ $x$ cố định, lấy tích phân theo $y$ |
| Tích phân lặp | Các mặt cắt xếp cạnh nhau phía trên trục $x$ | Tính một thể tích bằng hai tích phân bình thường |
| Định lý Fubini | Cái bảng cộng theo hàng và theo cột | Tự do chọn hướng cắt |
| Tích của hai hàm | Mọi mặt cắt cùng một dáng | Tách tích phân kép thành hai |
| Rắc rối ở góc | Tuyết vô hạn cạnh hố vô hạn | Kiểm tra chiều cao có bị chặn không trước khi đổi thứ tự |

## Thử nghĩ xem

1. Vì sao thể tích của phiến tuyết giữa hai mặt cắt tại $x$ và $x+h$ gần bằng $h\cdot A(x)$, và vì sao chưa thể nói là bằng đúng?
2. Hãy tính $\iint(x^2+y)\,dA$ với $x$ từ $0$ đến $1$ và $y$ từ $1$ đến $2$, mỗi thứ tự một lần.
3. Giả sử trong căn phòng dài, chiều cao bằng $0$ ở mọi chỗ, riêng trên đường $x=1$ thì bằng $5$. Alice sẽ tìm được gì, còn Oliver?

::: {.answers}
**Lời giải.** 1. Trong phiến tuyết, diện tích thay đổi chút ít từ mặt cắt này sang mặt cắt khác, nên thể tích nằm giữa $h$ lần diện tích nhỏ nhất và $h$ lần diện tích lớn nhất. Chỉ khi $h$ nhỏ dần thì chỗ chênh ấy mới không còn đáng kể. 2. Tính theo $y$ trước: $\int_1^2(x^2+y)\,dy=x^2+\frac32$, rồi $\frac13+\frac32=\frac{11}6$. Tính theo $x$ trước: $\int_0^1(x^2+y)\,dx=\frac13+y$, rồi $\frac13+\frac32=\frac{11}6$. 3. Cả hai đều tìm được $0$. Alice chỉ có một mặt cắt với diện tích $5$, các mặt khác đều có diện tích $0$, nên diện tích dưới đường của cô bằng $0$. Mỗi mặt cắt của Oliver chỉ có một cái kim dựng đứng, không có bề rộng nên không có diện tích. Một đường thẳng có thể tích bằng 0, vậy thể tích của đống tuyết cũng bằng $0$.
:::

## Ghi chú lịch sử

**Một quy tắc có ngoại lệ.** Suốt một thời gian dài, các nhà toán học đổi thứ tự hai tích phân mà không mảy may lo nghĩ. Một bài điểm sách in ở Paris năm 1870, viết về cuốn tiểu sử Augustin Louis Cauchy, kể lại chuyện ấy đã thay đổi ra sao. Gauss từng nhận xét rằng hai kết quả chỉ có thể khác nhau nếu hàm trở nên vô hạn ở đâu đó. Chàng trai trẻ Cauchy nghiên cứu các trường hợp này và tính được hiệu của hai kết quả. Legendre phải viết nhận xét về công trình, và bản nhận xét vừa nghiêm khắc vừa khô khan. Đống tuyết cạnh cái hố cũng thuộc loại này: mọi rắc rối đều nằm ở một góc, nơi chiều cao không bị chặn.

*Nguồn: Bulletin des sciences mathématiques et astronomiques, tập 1, 1870, trang 105, Numdam.*

**Người mà định lý mang tên.** Guido Fubini sinh ở Venice năm 1879, là con một thầy giáo dạy toán. Ông nhỏ người, giọng sang sảng, và ai cũng thích những câu đùa của ông. Từ năm 1908 ông dạy ở Turin. Trong Chiến tranh thế giới thứ nhất, ông nghiên cứu cách bắn pháo cho trúng, và về sau ông giúp hai con trai, đều là kỹ sư, giải các bài toán của họ. Năm 1938, các đạo luật chủng tộc của Ý buộc ông rời ghế giáo sư, và năm 1939 ông cùng gia đình sang Mỹ. Bài báo chứa định lý của ông có nhan đề giản dị là "Về các tích phân bội". Ngày nay, mỗi lần có người cắt một tích phân kép thành lát, tên ông lại được nhắc đến.

*Nguồn: MacTutor History of Mathematics, "Guido Fubini"; Encyclopedia of Mathematics, "Fubini theorem".*
