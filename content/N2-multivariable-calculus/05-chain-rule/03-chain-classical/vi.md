---
title: Nhánh cây bị bỏ quên
form: 2
quote: "Chiếc thùng này tự lớn khi có người quay tay quay. Xin đừng cho ăn."
by: "Nhãn dán trên một chiếc thùng ở ga trên"
---

Mười tám lít táo vừa khít chiếc thùng, cho đến khi Oliver quay tay quay thêm một chút.

Thùng là của bác giữ cáp. Bác không thích giữ nhiều thùng, nên đã đóng một chiếc thùng biết lớn. Thùng có đáy vuông, bốn vách, một cái nắp và hai tay quay. Chuyến sau cần chở nhiều táo hơn, nên Oliver quay tay quay thứ nhất từ 1 lên 1,1, nhẩm một lát rồi đổ thêm 1,2 lít táo. (Một lít táo ở đây là một lít chỗ chứa có xếp táo, kể cả những khe hở.) Vẫn chưa đầy. Táo lăn từ vách này sang vách kia, đâm vào nhau lộc cộc như đang chơi bowling. Bác giữ cáp lấy ca ra đong, thấy chỗ trống mới có hơn 3 lít một chút.

Chỗ trống ấy ở đâu ra mà Oliver không hề hay biết?

![Hình 1. Thùng đã lớn lên, nhưng Oliver chỉ mang táo cho một phần của chỗ mới. Thùng được vẽ to hơn thật.](figs/01-vi.svg)

## Cái cây có gốc ở trên

Bác giữ cáp thuộc lòng chiếc thùng của mình. Hai tay quay ở $s$ và $t$. Đáy thùng là hình vuông có cạnh $x=s+t$ đềximét, vách cao $y=st$ đềximét. Một đềximét khối là một lít, nên thùng chứa $z=x\cdot x\cdot y=x^2y$ lít. Với $s=1$ và $t=2$ ta có $x=3$, $y=2$ và $z=9\cdot2=18$.

Bác vẽ ra xem cái gì phụ thuộc cái gì. Trên cùng là $z$. Từ $z$ có một nhánh xuống $x$ và một nhánh xuống $y$, vì chỗ chứa phụ thuộc cả hai. Từ mỗi chữ ấy lại có nhánh xuống $s$ và $t$. Hình vẽ trông như một cái cây bị ai trồng lộn ngược. Cạnh mỗi nhánh, bác ghi chữ ở trên thay đổi gấp mấy lần chữ ở dưới, tính tại đây, khi hai tay quay ở 1 và 2.

![Hình 2. Cây của chiếc thùng. Từ z xuống s có hai đường. Đường bên phải là đường Oliver bỏ quên.](figs/02-vi.svg)

Cạnh đáy $x=s+t$ tăng đúng bằng $s$: độ dốc 1. Chiều cao $y=st$ tăng gấp $t=2$ lần $s$. Chỗ chứa $x^2y$ có độ dốc $2xy=2\cdot3\cdot2=12$ theo $x$, khi chiều cao giữ nguyên, và độ dốc $x^2=9$ theo $y$, khi đáy giữ nguyên.

Oliver chỉ đi theo nhánh bên trái: $12\cdot1=12$ lít cho một đơn vị của tay quay, vậy là $12\cdot0{,}1=1{,}2$ lít. Nhưng còn một đường thứ hai xuống $s$, đi qua chiều cao. Đường này cho $9\cdot2=18$, lớn hơn đường kia. Cả hai là $12+18=30$, và quay thêm $0{,}1$ thì được 3 lít.

| Từ $z$ xuống | Qua cạnh đáy $x$ | Qua chiều cao $y$ | Tổng |
|---|---:|---:|---:|
| tay quay thứ nhất $s$ | $12\cdot1=12$ | $9\cdot2=18$ | 30 |
| tay quay thứ hai $t$ | $12\cdot1=12$ | $9\cdot1=9$ | 21 |

Đó là **cách đọc quy tắc đạo hàm của hàm hợp trên cây**: muốn biết $z$ thay đổi ra sao theo $s$, hãy đi theo mọi đường từ $z$ xuống $s$, nhân các độ dốc dọc mỗi đường, rồi cộng các đường lại. Điều kiện vẫn như ở 5.1. Mỗi chữ phải là hàm khả vi của những chữ ngay bên dưới, và mọi độ dốc đều lấy tại đây.

::: {.verse}
**Cây trồng ngược**

| Cây gì gốc ở trên cao,
| Cành buông xuống đất, chữ nào cũng treo.
| Muốn từ gốc xuống thì theo
| Từng cành có $s$, đừng trèo cành $t$.
| Cùng cành thì cứ nhân về,
| Khác cành thì cộng, đừng chê nhánh rời.
| Hôm nay quên nắp mất rồi,
| Táo còn thiếu mãi, xin mời đổ thêm.
:::

## Hai lớp sát vách, một lớp dưới nắp

Hai đường ấy, ta sờ được tận tay. Ta xem chỗ chứa có thêm những gì khi $s$ đi từ 1 đến 1,1. Cạnh đáy từ 3 thành 3,1, chiều cao từ 2 thành $1{,}1\cdot2=2{,}2$.

Đáy rộng ra, nên chỗ chứa có thêm một lớp sát mỗi vách ở hai phía. Mỗi lớp dài 3, cao 2, dày $0{,}1$, chứa $0{,}6$ lít. Hai lớp ấy chính là $1{,}2$ lít của Oliver. Thùng còn cao lên, nên có thêm một lớp nằm ngay dưới nắp. Lớp này dài 3, rộng 3, dày $0{,}2$, chứa $9\cdot0{,}2=1{,}8$ lít. Đó là phần Oliver đã quên.

![Hình 3. Chỗ chứa mới, vẽ đúng tỉ lệ. Bên trái là thùng nhìn từ trên xuống, với hai lớp sát vách. Bên phải là thùng nhìn từ bên cạnh, với lớp nằm dưới nắp.](figs/03-vi.svg)

Bây giờ thùng chứa $3{,}1^2\cdot2{,}2=21{,}142$ lít, tức là thêm $3{,}142$ lít, riêng ba lớp ấy đã chiếm 3 lít. Còn $0{,}142$ lít nằm ở các mép, nơi các lớp không chạm tới nhau. Vì sao được phép bỏ qua phần này? Vì mỗi mẩu ở mép nhỏ theo hai chiều cùng một lúc, còn mẩu ở góc nhỏ theo cả ba chiều.

| $s$ tăng thêm | Chỗ chứa thật sự thêm | 30 nhân phần tăng | Ở các mép |
|---:|---:|---:|---:|
| 0,1 | 3,142 | 3 | 0,142 |
| 0,01 | 0,301402 | 0,3 | 0,001402 |
| 0,001 | 0,030014 | 0,03 | 0,000014 |

Mỗi lần phần tăng nhỏ đi 10 lần thì phần ở mép nhỏ đi khoảng 100 lần. Vì vậy số 30 đúng là độ dốc tại đây, như quy tắc đã nói.

## Ký hiệu không nói hết mọi điều

Trong sách, điều ấy được viết là $\frac{\partial z}{\partial s}=\frac{\partial z}{\partial x}\frac{\partial x}{\partial s}+\frac{\partial z}{\partial y}\frac{\partial y}{\partial s}$. Chữ $\partial$ cong cong có nghĩa là chỉ một chữ thay đổi. Với $\frac{\partial z}{\partial x}$ thì $x$ thay đổi còn $y$ đứng yên. Với $\frac{\partial z}{\partial s}$ thì tay quay $s$ thay đổi còn tay quay $t$ đứng yên. Ký hiệu không cho thấy những chữ nào đứng yên, ta phải tự biết. Nhìn vào cây là biết.

Bác giữ cáp đã học được điều này vào một buổi tối mùa thu. Tối hôm ấy, khắp núi đều lạnh dần, ở cột nào nhiệt độ cũng giảm $0{,}05$ độ mỗi phút. Cùng lúc đó cabin 1 chạy về phía sông băng, mỗi phút 200 mét, mà ở đoạn ấy cứ 100 mét lại mất $0{,}3$ độ. Nhiệt độ $w$ phụ thuộc vị trí $x$ và thời gian $t$. Nhưng vị trí cũng phụ thuộc thời gian. Thế nên chữ $t$ treo trên cây ở hai chỗ: một chỗ dưới $x$, một chỗ ngay dưới $w$.

![Hình 4. Cây của buổi tối hôm ấy. Thời gian đến với nhiệt độ theo hai đường. Ở cột thì chỉ có đường đi thẳng.](figs/04-vi.svg)

| Nhiệt kế ở đâu | Qua vị trí | Thẳng từ thời gian | Độ mỗi phút |
|---|---:|---:|---:|
| trên cột, cột đứng yên | $-0{,}3\cdot0=0$ | $-0{,}05$ | $-0{,}05$ |
| trong cabin 1 | $-0{,}3\cdot2=-0{,}6$ | $-0{,}05$ | $-0{,}65$ |

Cột cho biết $\frac{\partial w}{\partial t}=-0{,}05$: thời gian trôi, vị trí được giữ yên. Cabin cho biết $\frac{dw}{dt}=-0{,}65$: thời gian trôi và kéo cả vị trí đi theo. Cả hai đều lấy mức thay đổi nhiệt độ chia cho cùng một khoảng thời gian, nhưng trên cây, cabin có nhiều hơn một đường.

## Con đường bằng phẳng cho con la

Từ ga trên, một con la chở chiếc thùng đến căn nhà gỗ rồi đi xa hơn nữa. Đường mà bằng phẳng thì chẳng quả táo nào lăn ra. Làm sao tìm được một con đường bằng phẳng trên bản đồ độ cao?

Trên bản đồ của căn nhà gỗ, $x$ là số kilômét về phía đông, $y$ là số kilômét về phía bắc. Bản đồ có một quy luật cho độ cao, tính bằng mét:

$$h(x;\ y)=1200+100(3x-x^3)+100(3y-y^3)$$

Hai độ dốc, tính bằng mét trên một kilômét, là $300(1-x^2)$ về phía đông và $300(1-y^2)$ về phía bắc. Chiếc thùng đang chờ ở điểm $(\frac12;\ 0)$. Độ cao ở đó là $1200+150-12{,}5=1337{,}5$ mét, còn hai độ dốc là $300\cdot\frac34=225$ về phía đông và $300$ về phía bắc.

Trên con đường bằng, $y$ phụ thuộc $x$. Vậy độ cao phụ thuộc $x$ hai lần, một lần trực tiếp và một lần qua $y$, giống như nhiệt độ phụ thuộc thời gian. Nếu cứ sang đông một kilômét, con đường lại lên bắc $m$ kilômét, thì hai đường trên cây cộng lại là

$$225+300\cdot m.$$

Trên đường bằng, tổng này phải bằng 0. Vậy $m=-\frac{225}{300}=-\frac34$. Cứ sang đông 10 mét thì phải đi về phía nam $7{,}5$ mét.

Bác giữ cáp thử ngay. Nếu chỉ đi 10 mét về phía đông, ta sẽ đứng cao hơn trước quá 2 mét. Đi thêm $7{,}5$ mét về phía nam thì quy luật của bản đồ cho khoảng $1337{,}485$ mét. Như vậy là thấp mất một xentimét rưỡi, vì bác đi thẳng, còn con đường bằng thật thì hơi cong. Nếu chỉ đi một phần mười quãng ấy, tức là sang đông 1 mét, thì sai số chỉ còn một phần trăm, chừng $0{,}15$ milimét.

![Hình 5. Đường mức 1337,5 mét trên bản đồ của căn nhà gỗ. Mũi tên gradient vuông góc với đường ấy. Thanh ngắn chỉ hướng đi 10 sang đông, 7,5 xuống nam.](figs/05-vi.svg)

Tổng $225\cdot1+300\cdot(-\frac34)=0$ cũng chính là tích vô hướng của gradient $(225;\ 300)$ với hướng $(1;\ -\frac34)$ của con đường. Tích bằng 0 nên hai mũi tên vuông góc với nhau. Đó là lý do của điều Chương 4 đã nói về gradient và đường mức: dọc theo đường mức độ cao không đổi, vì hai đường trên cây, ở đây là $225$ và $-225$, triệt tiêu nhau.

Làm cách này thì không cần có công thức của con đường. Chẳng ai phải giải phương trình của bản đồ để tìm $y$. Người ta gọi đó là **lấy đạo hàm của hàm ẩn**, vì $y$ ẩn trong một phương trình mà ta vẫn tính được đạo hàm.

Nhưng ta vừa chia cho 300, độ dốc về phía bắc. Tại điểm $(2;\ 1)$, độ dốc ấy là $300(1-1^2)=0$, còn độ dốc về phía đông là $300(1-2^2)=-900$. Hai đường trên cây cộng lại là $-900+0\cdot m$, và không số $m$ nào làm cho tổng ấy bằng 0. Ở đó con đường bằng chạy thẳng về phía bắc, ngay tại điểm ấy không nhích sang đông chút nào. Còn một điều nữa ta mới chỉ tin mà chưa chứng minh: quanh $(\frac12;\ 0)$ quả thật có một con đường bằng, và con đường ấy có độ dốc. Chương 8 sẽ chứng minh rằng điều này đúng ở quanh mỗi điểm có độ dốc về phía bắc khác 0, miễn là các độ dốc thay đổi liên tục.

![Hình 6. Đường mức 1200 mét đi qua (2; 1). Đường ấy gồm một hình bầu dục và một đường thẳng. Tại (2; 1), độ dốc về phía bắc bằng 0, và con đường chạy thẳng về phía bắc.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Các bước của câu chuyện, và hai chỗ phải cẩn thận.](figs/07-vi.svg)

Oliver đi lấy nốt chỗ táo còn thiếu. Con la lên đường với chiếc thùng đầy, chẳng quả nào lăn được nữa. Bác giữ cáp đứng nhìn theo mãi đến khúc quanh cuối cùng. "Chỗ nào dốc bao nhiêu thì bác biết", bác nói, "nhưng bác không có bảng ghi độ cao." Nếu chỉ biết rằng dọc đường chưa chỗ nào dốc quá một mức nào đó, thì đến tối con la có thể đứng cao hơn bây giờ nhiều nhất bao nhiêu?

## Bí mật toán học

> **Dạng cổ điển của quy tắc đạo hàm của hàm hợp.** Nếu $x=x(s;\ t)$ và $y=y(s;\ t)$ khả vi tại $(s;\ t)$, còn $z=f(x;\ y)$ khả vi tại điểm $(x;\ y)$ tương ứng, thì
> $$\frac{\partial z}{\partial s}=\frac{\partial z}{\partial x}\frac{\partial x}{\partial s}+\frac{\partial z}{\partial y}\frac{\partial y}{\partial s}.$$
>
> **Một đường đi thẳng và một đường qua $x$.** Nếu $w=f(x;\ t)$ và $x=x(t)$ khả vi thì
> $$\frac{dw}{dt}=\frac{\partial f}{\partial x}\frac{dx}{dt}+\frac{\partial f}{\partial t}.$$
>
> **Đường mức.** Nếu đường cong khả vi $\gamma$ nằm trên một đường mức của hàm khả vi $f$ thì $\nabla f(\gamma(t))\cdot\gamma'(t)=0$.
>
> **Đạo hàm của hàm ẩn.** Nếu $F(x;\ \phi(x))=0$ với $F$ và $\phi$ khả vi, và $\frac{\partial F}{\partial y}\ne0$ tại điểm ấy, thì
> $$\phi'(x)=-\frac{\partial F/\partial x}{\partial F/\partial y}.$$

Ở dòng đầu, $z$ và $f$ là chỗ chứa của chiếc thùng. Ở dòng thứ hai, $f$ là quy luật của nhiệt độ, còn $w$ là số đọc được trong cabin. Ở dòng cuối, $\phi$ (phi) là tên của con đường bằng khi coi nó là một hàm: $\phi(x)$ là số $y$ của con đường ứng với $x$, và $\phi'(x)$ là số $m$ của ta. Với con la, ta lấy $F$ là độ cao trừ đi $1337{,}5$, để con đường là nơi $F=0$. Mọi độ dốc của $F$ đều lấy tại điểm $(x;\ \phi(x))$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cây phụ thuộc | Chữ mà ta hỏi đến đứng trên cùng | Thấy cái gì phụ thuộc cái gì |
| Đường nào cũng phải tính | Hai lớp sát vách, một lớp dưới nắp: $12+18=30$ | Không bỏ sót phần thay đổi nào |
| Phần ở mép | $0{,}142$, rồi $0{,}0014$ | Hiểu vì sao độ dốc là số đúng |
| $\frac{dw}{dt}$ và $\frac{\partial w}{\partial t}$ | Cabin và cột | Nói rõ cái gì đứng yên |
| Con đường bằng | $225+300m=0$ | Tìm hướng đi mà không phải giải phương trình |

## Thử nghĩ xem

1. Cho $z=xy$ với $x=s^2$ và $y=s+t$. Dùng cây để tìm $\frac{\partial z}{\partial s}$ tại $s=1$, $t=1$.
2. Điểm $(1;\ 2)$ nằm trên đường cong $x^3+y^3=9$. Độ dốc của đường cong tại đó là bao nhiêu?
3. Vào buổi tối lạnh ấy, một cabin từ phía sông băng trở về, mỗi phút cũng đi 200 mét. Nhiệt kế của cabin thay đổi thế nào?

::: {.answers}
**Lời giải.** 1. Ở đây $x=1$ và $y=2$. Các độ dốc là $y=2$ theo $x$ và $x=1$ theo $y$, bên dưới là $2s=2$ và $1$. Vậy $2\cdot2+1\cdot1=5$. 2. Các độ dốc của $x^3+y^3-9$ là $3x^2=3$ và $3y^2=12$, nên độ dốc của đường cong là $-\frac3{12}=-\frac14$. 3. Qua vị trí, mỗi phút ấm thêm $-0{,}3\cdot(-2)=0{,}6$ độ, còn thẳng từ thời gian thì lạnh đi $0{,}05$ độ. Vậy mỗi phút nhiệt độ tăng $0{,}55$ độ.
:::

## Ghi chú lịch sử

**Một đống dấu ngoặc.** Leonhard Euler và nhiều người khác viết đạo hàm riêng bằng chữ $d$ thường rồi đặt trong dấu ngoặc. Năm 1786, Adrien-Marie Legendre dùng chữ $\partial$ cong thay vào, và ông viết rằng làm thế là để tránh mọi sự nhập nhằng. Nhưng rồi ông bỏ ký hiệu ấy. Năm 1841, Carl Gustav Jacob Jacobi đem nó trở lại. Ông than rằng cả một đống dấu ngoặc là gánh nặng cho người đọc lẫn người viết, vì vậy ông thích dùng dấu $d$ cho thay đổi thông thường và dấu $\partial$ cho thay đổi riêng.

*Nguồn: Jeff Miller và các cộng tác viên, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics Archive. C. G. J. Jacobi, "Ueber die Functionaldeterminanten" (1841), bản tiếng Đức do P. Stäckel biên tập, 1896.*
