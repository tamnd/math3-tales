---
title: Cắt về đông, cắt về bắc
form: 2
quote: "Ngọn núi thì đâu ra đấy. Chỉ có khách là cứ mỗi người đi một hướng."
by: "Ông Edmund, hãng Edmund & Sons, chi nhánh Đỉnh Núi"
---

Trên quầy hàng trong căn nhà gỗ có một ngọn núi bán theo lát.

Ngọn núi ấy bằng thạch cao, dài bốn mươi xentimét, rộng bốn mươi xentimét, chép y hệt ngọn núi ngoài kia. Một hạt cườm đỏ gắn chính giữa thay cho căn nhà gỗ. Đứng sau quầy là ông Edmund. Hãng Edmund & Sons nước nào cũng có một cửa hàng, cửa hàng nào cũng có một ông Edmund, và ông Edmund nào cũng đo mọi thứ hai lần rồi than phiền về bưu điện. Ông Edmund này trông coi chi nhánh Đỉnh Núi. Ông cắt thạch cao bằng sợi dây thép như người ta cắt pho mát, rồi gói từng lát vào giấy.

Phía trên cửa ra vào treo một tấm biển: *Độ dốc của ngọn núi này: 300 mét mỗi kilômét.* Chữ thếp vàng hẳn hoi, vậy mà chưa vị khách nào đi về mà không phàn nàn. Người đi về đông bảo biển chỉ đúng được mấy bước đầu. Người đi về nam thì chạy suốt quãng đường, mà nào có vội gì. Người đi về tây bắc bưng chén trà đầy, đi mãi vẫn trên đất bằng, và muốn hỏi người ta cất cái dốc ở đâu.

"Tôi đo hai lần rồi," ông Edmund nói. Ông không nói dối. Cả hai lần ông đều đo về phía đông.

Alice và Oliver vừa theo đường con la lên tới nơi. Trên một con đường, mỗi chỗ chỉ có một độ dốc. Nhưng ở đây, bước ra khỏi cửa là muốn đi hướng nào cũng được. Vậy độ dốc của một ngọn núi là gì?

## Tấm bản đồ bên cạnh khối thạch cao

Muốn cắt cho trúng thì phải biết chỗ nào ở đâu. Ông Edmund trải tấm bản đồ ra cạnh khối thạch cao.

![Hình 1. Ngọn núi thạch cao và tấm bản đồ của nó. Trên bản đồ, mỗi đường nối những chỗ cao bằng nhau, số ghi bằng mét. Đường như thế gọi là đường mức. A là căn nhà gỗ ở (0; 0), B là đỉnh núi ở (1; 1), C là đáy chỗ trũng ở (−1; −1).](figs/01-vi.svg)

Căn nhà gỗ ở $(0;\ 0)$. Số thứ nhất, $x$, đếm số kilômét về phía đông, số thứ hai, $y$, đếm số kilômét về phía bắc. Những chữ như $x$ và $y$ gọi là **biến**, vì giá trị của chúng biến đổi được. Trên ngọn núi này, độ cao tính bằng mét tuân theo một quy tắc duy nhất:

$$h(x;y)=1200+100\,(3x-x^3)+100\,(3y-y^3)$$

Ở căn nhà gỗ, cả hai ngoặc đều bằng $0$, nên độ cao là $1200$ mét. Trên cả tấm bản đồ, không chỗ nào cao hơn đỉnh B với $1600$ mét, cũng không chỗ nào thấp hơn C với $800$ mét. Trên mép bản đồ có ba chỗ cao bằng B và ba chỗ thấp bằng C. Mười xentimét thạch cao ứng với một kilômét núi, chiều ngang cũng thế mà chiều cao cũng thế. Vì vậy dốc trên quầy hàng bao nhiêu thì dốc ngoài kia đúng bấy nhiêu.

## Nhát cắt về phía đông

Ông Edmund kéo sợi dây thép đi qua hạt cườm đỏ, thẳng từ tây sang đông. Ông nhấc nửa phía trước ra, và Oliver cúi xuống nhìn mặt cắt. Mép trên của mặt cắt là một đường cong, hiền lành như đường cong trong vở bài tập.

![Hình 2. Nhát cắt từ tây sang đông, đi qua căn nhà gỗ. Chiều cao được vẽ lớn gấp ba lần. Đường thẳng màu xanh tiếp xúc với đường cong ở căn nhà gỗ, cứ đi một kilômét thì lên 300 mét.](figs/02-vi.svg)

Trên nhát cắt này, chỗ nào $y$ cũng bằng $0$, nên ngoặc chứa $y$ cũng bằng $0$. Độ cao là $1200+100\,(3x-x^3)$, chỉ còn $x$ được phép thay đổi. Đây là một câu hỏi cũ: tại một điểm, đường cong dốc bao nhiêu? Ta đi một quãng về phía đông, lấy phần lên cao chia cho quãng đường, rồi cho quãng đường ngắn dần. Chẳng hạn sau $0{,}1$ kilômét, $3x-x^3$ bằng $0{,}3-0{,}001=0{,}299$, nên độ cao là $1229{,}9$ mét, tức là đã lên $29{,}9$ mét.

| Quãng đường về đông (km) | Độ cao (m) | Phần lên cao (m) | Phần lên cao : quãng đường |
|---:|---:|---:|---:|
| 1 | 1400 | 200 | 200 |
| 0,5 | 1337,5 | 137,5 | 275 |
| 0,1 | 1229,9 | 29,9 | 299 |
| 0,01 | 1202,9999 | 2,9999 | 299,99 |

Cột cuối tiến về $300$. Thì ra tấm biển thếp vàng nói đúng, nhưng chỉ đúng cho một chỗ và một hướng.

Số này gọi là **đạo hàm riêng** của độ cao theo $x$ tại căn nhà gỗ: đó là độ dốc khi chỉ có $x$ thay đổi còn $y$ đứng yên. Gọi là "riêng" vì nó chỉ nói về phần thay đổi do riêng một mình $x$ gây ra. Người ta viết nó bằng chữ d tròn:

![Hình 3. Cách đọc ký hiệu. Chữ d tròn báo rằng chỉ biến nằm dưới thay đổi, mọi biến khác đứng yên.](figs/03-vi.svg)

## Nhát cắt về phía bắc

Rồi ông Edmund lấy trên kệ xuống một ngọn núi thạch cao thứ hai và kéo dây từ nam lên bắc. Bây giờ $x$ đứng yên ở $0$, còn $y$ thay đổi. Trong quy tắc tính độ cao, $x$ và $y$ giữ hai vai y hệt nhau, nên bảng cho hướng bắc cũng gồm đúng những con số ấy. Tại căn nhà gỗ, đạo hàm riêng theo $y$ cũng là $300$.

Không cần lập một bảng mới cho từng chỗ. Trên nhát cắt về đông, $y$ đứng yên, nên phần nào chỉ chứa $y$ là một số cố định, và độ dốc của một số cố định bằng $0$. Còn lại là đạo hàm của $300x-100x^3$, như trong N1, cuốn sách về hàm một biến. Với hướng bắc thì ngược lại:

$$\frac{\partial h}{\partial x}=300\,(1-x^2)\qquad\frac{\partial h}{\partial y}=300\,(1-y^2)$$

Hai công thức này cho độ dốc ở mọi chỗ, nên lần nào cũng phải nói rõ là chỗ nào. Ở căn nhà gỗ, hai độ dốc là $300$ và $300$. Đi nửa kilômét về đông, đến $(0{,}5;\ 0)$, hai độ dốc là $225$ và $300$. Đi trọn một kilômét, đến $(1;\ 0)$, thì còn $0$ và $300$: đứng ở đó mà nhìn về đông thì trước mũi giày là đất bằng, còn độ dốc về bắc vẫn y như ở căn nhà gỗ.

## Nhát cắt thứ ba

Oliver muốn mua một lát không về đông cũng không về bắc. Muốn chỉ một hướng, ta vẽ một mũi tên trên bản đồ. Cậu chọn 3 về đông, 4 về bắc, vì mũi tên ấy dài đúng $5$, rồi thay $3t$ và $4t$ vào quy tắc tính độ cao. Phần $3x+3y$ cho số mét lên cao là $100\,(9t+12t)=2100\,t$. Phần lũy thừa ba chỉ lấy bớt $9100\,t^3$, với $t$ nhỏ thì chẳng đáng kể. Thế là Oliver ghi độ dốc $2100$.

Cậu nhìn con số, rồi nhìn ra cửa sổ. Mỗi kilômét mà lên $2100$ mét thì gần như là một bức tường, vậy mà trên đó đang có một con bò gặm cỏ.

Alice không đo lại độ cao, cô bé đo quãng đường. Mũi tên dài $5$ kilômét, nên đường đến $(3t;\ 4t)$ dài $5t$ kilômét chứ đâu phải $t$. Lấy $2100\,t$ mét chia cho quãng đường thật thì được $2100:5=420$, và con bò hết nguy hiểm.

Để cho chắc, hai bạn thu mũi tên ngắn lại năm lần. Mũi tên $(\frac35;\frac45)$ dài đúng một kilômét, vì $0{,}36+0{,}64=1$. Ai đi $s$ kilômét theo mũi tên ấy thì đến $(0{,}6s;\ 0{,}8s)$. Trong quy tắc tính độ cao, $3x+3y$ thành $1{,}8s+2{,}4s=4{,}2s$, còn $x^3+y^3$ thành $0{,}216s^3+0{,}512s^3=0{,}728s^3$. Vậy mép của nhát cắt thứ ba là

$$1200+420\,s-72{,}8\,s^3$$

Sau $0{,}1$ kilômét, độ cao là $1241{,}9272$, tức là độ dốc $419{,}272$. Sau $0{,}01$ kilômét, độ cao là $1204{,}1999272$, tức là $419{,}99272$. Tại căn nhà gỗ, độ dốc theo hướng này là $420$.

![Hình 4. Nhát cắt thứ ba. Bên trái là mũi tên trên bản đồ: 0,6 về đông và 0,8 về bắc hợp thành quãng đường 1 kilômét. Bên phải là mép của nhát cắt về đông và của nhát cắt theo mũi tên, chiều cao vẽ lớn gấp ba lần.](figs/04-vi.svg)

Ông Edmund đo lại lần thứ hai. Về đông 300, về bắc 300, vậy mà ở giữa lại có một lối dốc hơn cả hai!

Độ dốc theo một hướng tùy chọn gọi là **đạo hàm theo hướng**: đó là phần lên cao cho một đơn vị đường đi, khi ta xuất phát từ chỗ đang xét và đi thẳng theo một mũi tên dài $1$. Hai đạo hàm riêng chính là đạo hàm theo hướng của hai mũi tên $(1;0)$ và $(0;1)$. Mũi tên dài gấp năm thì con số cũng lớn gấp năm, và khi ấy phải nói rõ.

Thêm vài nhát cắt nữa là có độ dốc theo tám hướng, xòe ra như nan hoa bánh xe. Chẳng hạn đi về tây bắc thì sang tây bao nhiêu, lên bắc bấy nhiêu. Phần $x$ lấy đi, $y$ trả lại đủ, nên đi đến đâu độ cao cũng là $1200$. Đó là vị khách bưng chén trà.

![Hình 5. Độ dốc tại căn nhà gỗ theo tám hướng, tính bằng mét trên một kilômét. Màu cam là lên, màu xanh là xuống, màu xám là đi trên đất bằng. Hai số 424 đã làm tròn.](figs/05-vi.svg)

::: {.verse}
**Tấm biển trước cửa**

| Người đi đông bước leo cao,
| Người đi nam xuống ào ào như bay.
| Người sang tây bắc, lạ thay,
| Chén trà bưng mãi vẫn đầy chẳng vơi.
| Biển vàng một số sáng ngời,
| Chưa từng hỏi khách: khách ơi, hướng nào?
:::

## Khi biến kia ở lại

Trên ngọn núi, biến nào đứng yên thì biến mất khỏi phép tính. Không phải lúc nào cũng vậy. Ông Edmund gói các lát núi trong những chiếc hộp đáy vuông. Với chiếc hộp, $x$ và $y$ mang nghĩa mới: $x$ bây giờ là chiều cao của hộp, $y$ là cạnh đáy, đều tính bằng đềximét. Thể tích là $xy^2$. Chiếc hộp cao $2$, cạnh đáy $3$, chứa được $18$ đềximét khối. Nới chiều cao hay nới cạnh đáy thì hộp to ra nhanh hơn?

Nếu chỉ tăng chiều cao từ $2$ lên $2{,}01$, thể tích thành $2{,}01\cdot9=18{,}09$. Thêm $0{,}01$ chiều cao thì được thêm $0{,}09$, vậy độ dốc là $9$. Cái đáy vuông đứng yên, nhưng vẫn ở lại trong kết quả dưới dạng thừa số $y^2=9$. Nếu chỉ tăng cạnh đáy từ $3$ lên $3{,}01$, thể tích thành $2\cdot9{,}0601=18{,}1202$, và độ dốc tiến về $12$. Vậy nới cạnh đáy thì nhanh hơn, và lần này chính chiều cao ở lại làm thừa số:

$$\frac{\partial(xy^2)}{\partial x}=y^2\qquad\frac{\partial(xy^2)}{\partial y}=2xy$$

![Hình 6. Một chiếc hộp, hai cách lớn lên. Cao thêm một chút là thêm một tấm mỏng diện tích 9 ở trên nắp. Cạnh đáy dài thêm một chút là thêm hai tấm mỏng diện tích 6 ở hai bên.](figs/06-vi.svg)

Biến nào đứng yên thì cứ coi như một số cố định. Trong phép cộng nó biến mất, trong phép nhân nó ở lại làm thừa số.

| Ta hỏi | Ta đi | Tại căn nhà gỗ |
|---|---|---:|
| Đạo hàm riêng theo $x$ | dọc nhát cắt có $y$ cố định | 300 |
| Đạo hàm riêng theo $y$ | dọc nhát cắt có $x$ cố định | 300 |
| Đạo hàm theo hướng $(\frac35;\frac45)$ | theo đường thẳng về hướng ấy | 420 |
| Đạo hàm theo hướng $(-1;0)$ | về phía tây, ngược với nhát cắt đầu | −300 |

## Con đường đã đi

![Hình 7. Từ tấm biển đến vòng tám hướng. Phải nói rõ chỗ nào và hướng nào thì mới nói được độ dốc của ngọn núi.](figs/07-vi.svg)

Ông Edmund hạ tấm biển thếp vàng xuống. Ông sơn một tấm mới, chừa một dòng trống để điền hướng, một dòng trống để điền chỗ đứng.

Trong lúc chờ sơn khô, Oliver nghịch mấy con số của nhát cắt thứ ba. Cậu nhân độ dốc về đông với $0{,}6$, nhân độ dốc về bắc với $0{,}8$, rồi cộng lại:

$$0{,}6\cdot300+0{,}8\cdot300=180+240=420$$

Chiếc hộp cũng thế. Phép cộng cho $0{,}6\cdot9+0{,}8\cdot12=15$. Còn nếu chiều cao tăng $0{,}006$ và cạnh đáy tăng $0{,}008$, tức là đi một quãng $0{,}01$, thì thể tích thành $2{,}006\cdot3{,}008^2\approx18{,}1504$. Tính ra mỗi đơn vị đường đi được thêm $15{,}04$, và quãng càng ngắn thì càng gần $15$. Vậy là đỡ tốn thạch cao! Chỉ cần hai nhát cắt, mọi độ dốc khác cứ ngồi tính trên giấy là ra. Ông Edmund mừng quá, đặt khắc ngay một con dấu cao su: *Hai độ dốc biết hết mọi thứ*.

Đó là một định luật, hay chỉ vì ngọn núi này dễ tính? Chuyến thư sau mang đến câu trả lời.

## Bí mật toán học

> Cho $f$ gắn với mỗi chỗ một số $f(x;y)$, và $(a;b)$ là một chỗ nằm phía trong bản đồ của $f$.
>
> **Đạo hàm riêng:** giữ một biến đứng yên, lấy đạo hàm theo biến kia,
>
> $$\frac{\partial f}{\partial x}(a;b)=\lim_{t\to0}\frac{f(a+t;\,b)-f(a;b)}{t}$$
>
> $$\frac{\partial f}{\partial y}(a;b)=\lim_{t\to0}\frac{f(a;\,b+t)-f(a;b)}{t}$$
>
> **Đạo hàm theo hướng** của mũi tên $\mathbf u=(u_1;u_2)$ có độ dài $1$:
>
> $$D_{\mathbf u}f(a;b)=\lim_{t\to0}\frac{f(a+tu_1;\,b+tu_2)-f(a;b)}{t}$$
>
> Với $\mathbf u=(1;0)$ và $\mathbf u=(0;1)$, đó chính là hai đạo hàm riêng. Với mũi tên $c\,\mathbf u$, giới hạn ấy bằng $c\,D_{\mathbf u}f(a;b)$.

Cách đọc các ký hiệu: $\lim_{t\to0}$ là số mà thương tiến về khi quãng đường $t$ ngắn dần, từ cả hai phía. $\frac{\partial f}{\partial x}$ là đạo hàm riêng của $f$ theo $x$, nhiều người viết gọn là $f_x$. Chữ $\mathbf u$ nhỏ dưới chữ $D$ cho biết hướng đi. Có khi đạo hàm riêng không tồn tại, cũng như đường cong không có độ dốc ở chóp mái nhà. Nếu có nhiều hơn hai biến thì vẫn làm như thế: một biến thay đổi, mọi biến khác đứng yên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đạo hàm riêng | Mép của một nhát cắt, về đông hoặc về bắc | Xem riêng một biến làm kết quả đổi thế nào |
| Chữ d tròn | Mọi biến khác đứng yên | Biết biến nào đang thay đổi |
| Đạo hàm theo hướng | Nhát cắt theo mũi tên dài 1 | Biết độ dốc theo hướng tùy ý |
| Mũi tên dài quá | Con bò trên bức tường | Nhớ chia cho độ dài |
| Biến cố định làm thừa số | Cái đáy của chiếc hộp | Không đánh rơi nó |

## Thử nghĩ xem

1. Từ căn nhà gỗ, đi một kilômét về bắc, đến $(0;1)$. Ở đó, độ dốc về đông và độ dốc về bắc là bao nhiêu?
2. Cho $f(x;y)=x^2+3xy$. Tìm hai đạo hàm riêng tại $(1;2)$.
3. Ở một chỗ nọ, đạo hàm theo hướng $\mathbf u$ bằng $70$. Đạo hàm theo hướng ngược lại, $-\mathbf u$, bằng bao nhiêu, và vì sao?

::: {.answers}
**Lời giải.** 1. Về đông là $300\,(1-0)=300$, về bắc là $300\,(1-1)=0$. 2. Giữ $y$ cố định, đạo hàm là $2x+3y$, bằng $8$. Giữ $x$ cố định, đạo hàm là $3x$, bằng $3$. 3. Bằng $-70$. Ta vẫn đi trên nhát cắt ấy, nhưng theo chiều ngược lại, nên lên bao nhiêu thì thành xuống bấy nhiêu.
:::

## Ghi chú lịch sử

**Chữ d tròn.** Hầu tước de Condorcet dùng ký hiệu ∂ trong một bài viết năm 1770, nhưng lúc thì ông cho nó nghĩa này, lúc thì nghĩa khác. Năm 1786, Adrien-Marie Legendre là người đầu tiên viết $\frac{\partial u}{\partial x}$ như ta viết ngày nay, "để tránh mọi sự mơ hồ", rồi chính ông lại bỏ. Năm 1841, Carl Gustav Jacob Jacobi đem nó trở lại. Người khác đặt đạo hàm riêng trong dấu ngoặc, còn Jacobi thấy ngoặc chồng lên ngoặc thì khổ cả người đọc lẫn người viết. Ông để chữ d thẳng cho đạo hàm thường và lấy chữ d tròn cho đạo hàm riêng.

*Nguồn: Jeff Miller, "Earliest Uses of Symbols of Calculus", MacTutor, Đại học St Andrews.*

**Con phố dốc nhất.** Tháng 4 năm 2020, phố Baldwin ở Dunedin, New Zealand, giành lại danh hiệu con phố dốc nhất thế giới từ tay phố Ffordd Pen Llech ở Harlech, xứ Wales. Nhóm khiếu nại ở Dunedin đã so sánh hình dạng của hai con phố và nhận ra rằng phải nói rõ đo dọc theo đường nào, nếu không thì chẳng thể so công bằng một con phố thẳng với một con phố cong. Quy định bây giờ ghi rõ: đo dọc theo đường giữa của con phố. Đo như vậy, phố Baldwin dốc 34,8 phần trăm, còn Ffordd Pen Llech dốc 28,6 phần trăm.

*Nguồn: Guinness World Records, "Baldwin Street in New Zealand reinstated as the world's steepest street", tháng 4 năm 2020.*
