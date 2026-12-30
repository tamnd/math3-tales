---
title: Tốc độ của tốc độ
form: 2
quote: "Tôi vẫn ngồi yên một chỗ đấy chứ. Chính cái chén mới bỏ đi."
by: "Nửa chén trà, khai từ trên một chiếc quần"
---

Trên đường từ cối xay xuống thị trấn có bốn thùng thư, và xe trượt phải dừng ở cả bốn. Kéo xe là con la bà thợ xay cho mượn, mà con la này có bốn kiểu khởi hành. Giáo sư Abel vẫn còn nửa chén trà. Đằng nào ông cũng ướt rồi, nên ông tuyên bố từ nay trà là dụng cụ đo, cấm ai uống. Alice và Oliver được đi cùng, ngồi sau ông trên mấy bao bột, nhìn vào chén. Trên đường trường, khi tốc độ giữ nguyên, mặt trà phẳng, dù xe chạy nhanh đến đâu. Mỗi lần khởi hành, trà leo lên thành sau của chén, và mỗi lần dừng thì trà leo lên thành trước. *Trà đo cái gì, nếu không phải đo tốc độ?*

## Trà cho biết điều gì

Ta ghi lại tốc độ của xe trượt trong vài giây, một lần trên đường trường, một lần lúc khởi hành và một lần lúc dừng.

| | Tốc độ, từng giây một (m/s) | Thay đổi trong mỗi giây | Mặt trà |
|---|---|---:|---|
| Đường trường | 4; 4; 4; 4 | 0 | phẳng |
| Khởi hành | 0; 2; 4 | 2 | dâng ở phía sau |
| Dừng | 4; 2; 0 | −2 | dâng ở phía trước |

Mặt trà đi theo cột số thứ hai. Trà cho thấy tốc độ thay đổi nhanh đến mức nào. Tốc độ là hàm số của thời gian, nên bản thân tốc độ cũng có thể có đạo hàm. Đó là đạo hàm của đạo hàm, gọi là **đạo hàm cấp hai**. Gọi $f(t)$ là vị trí của xe trên đường, tính bằng mét. Khi đó $f'(t)$ là **vận tốc**, tức là tốc độ kèm theo dấu: dấu trừ nghĩa là xe đi lùi. Còn $f''(t)$ là tốc độ của tốc độ, gọi là **gia tốc**. Gia tốc cho biết mỗi giây vận tốc tăng thêm bao nhiêu mét trên giây, viết là m/s².

![Hình 1. Ba chiếc chén trên cùng một xe trượt đang đi sang phải. Chỉ khi tốc độ thay đổi, mặt trà mới nghiêng.](figs/01-vi.svg)

Mặt trà nghiêng bao nhiêu? Ở đây ta tin lời vật lý một câu: với gia tốc $a$, mặt trà có độ dốc khoảng $\frac a{10}$. Với $a=2$, độ dốc là $\frac15$. Trong chiếc chén rộng $8$ xentimét, trà ở thành sau khi ấy cao hơn lúc đầu $0{,}8$ xentimét. Chén đầy tới miệng thì không giữ nổi chừng ấy.

Nút bấc của Chương 7.1 cũng có gia tốc. Quãng đường là $\frac{t^2}{10}$, tốc độ là $\frac t5$, và đạo hàm của tốc độ là $\frac15$, lúc nào cũng như nhau. Mỗi giây, nút bấc nhanh thêm một phần năm mét trên giây. Sau đó là gì nữa? Đạo hàm của hằng số $\frac15$ là $0$.

![Hình 2. Nút bấc: quãng đường, tốc độ và gia tốc, xếp chồng từ trên xuống. Mỗi đồ thị cho biết độ dốc của đồ thị ngay phía trên.](figs/02-vi.svg)

::: {.verse}
**Nửa chén trà**

| Xe đều, nhanh mấy cũng yên,
| Mặt trà vẫn phẳng, chẳng nghiêng bên nào.
| Phóng đi, trà nhảy ngay vào
| Lòng ông, phanh lại, trà trào ra xa.
| Nhanh hay chậm, chẳng nói ra,
| Đổi nhanh, đổi chậm thì trà mới nghiêng.
:::

## Ba thùng thư

"Lần nào chẳng như lần nào," Oliver nói. "Lúc đầu đứng yên, sau thì chạy." Giáo sư đưa bút chì cho cậu và bắt cậu ghi lại con la đã làm gì. Lần nào cũng vậy, trước thời điểm $0$, xe trượt đứng yên.

| Thùng thư | Vị trí sau $t$ giây | Vận tốc | Đạo hàm cấp hai | Tại thời điểm $0$ |
|---|---:|---:|---:|---|
| thứ nhất | $2t$ | $2$ | $0$ | vận tốc nhảy từ 0 lên 2 |
| thứ hai | $t^2$ | $2t$ | $2$ | vận tốc không nhảy, đạo hàm cấp hai thì có |
| thứ ba | $\frac{t^3}3$ | $t^2$ | $2t$ | cả hai đều không nhảy |

Ở thùng thư thứ nhất, con la đang đà chạy thì dây mới căng. Đồ thị của vị trí có điểm gãy, và tại $0$ không có vận tốc, như chiếc bánh xe ở Chương 7.3. Một phần tư chỗ trà đi mất. Ở thùng thư thứ hai, lúc nào xe cũng có vận tốc, và vận tốc ấy bắt đầu từ $0$. Nhưng chỉ trong một khoảnh khắc mặt trà đã nghiêng hẳn, và trà bắn ra. Ở thùng thư thứ ba, con la đang mải nghĩ chuyện khác. Suốt một giây, con la rướn dần vào dây. Trà cũng ngả dần ra sau, và không rơi giọt nào.

![Hình 3. Ba lần khởi hành. Hàng trên là vị trí, dưới đó là vận tốc, dưới nữa là đạo hàm cấp hai. Mỗi lần, điểm gãy màu cam lùi xuống một hàng, và ngay dưới đó là bước nhảy. Đồ thị cuối của lần thứ nhất vẽ nhạt, vì tại 0 ngay cả đạo hàm cấp một cũng không có.](figs/03-vi.svg)

Ở hàng trên cùng, lần thứ hai và lần thứ ba trông gần như nhau. Mắt không nhận ra chỗ khác nhau, phải có trà mới biết.

## Thùng thư thứ tư

Đến thùng thư thứ tư, con la đi quá đà, lên một con dốc nhỏ. Xe trượt ngược xuống, con la giữ dây lại, nên xe lùi chậm dần. Xe đứng yên đúng chỗ thùng thư, rồi khởi hành lại ngay. Ta tính vị trí từ thùng thư, phía trước là dương, và lấy thời điểm $0$ là lúc xe đứng đúng ở đó. Trong hai giây cuối trước lúc ấy, vị trí là $t^2$, từ lúc ấy trở đi là $t^3$. Như vậy tại thời điểm $-2$, xe ở quá thùng thư $4$ mét, và vận tốc là $2\cdot(-2)=-4$, nghĩa là xe đang lùi $4$ mét trên giây.

Oliver tính cẩn thận. Tại thời điểm $0$, cả hai công thức đều cho vị trí $0$. Hai vận tốc là $2t$ và $3t^2$, cũng đều cho $0$. "Khớp rồi," cậu nói. "Một chuyến đi êm ru." Và cậu cầm lấy chén trà, tự tin bưng ngay trên đùi mình.

Giờ tới bước tiếp theo. Đạo hàm cấp hai bên trái là $2$, bên phải là $6t$. Tại $0$, bên này nói $2$, bên kia nói $0$. Mặt trà đang nghiêng, thế mà chỉ trong một khoảnh khắc phải nằm phẳng. Thế là quần Oliver cũng ướt y như quần giáo sư.

![Hình 4. Lần khởi hành thứ tư. Vị trí khớp, vận tốc khớp, còn đạo hàm cấp hai thì không.](figs/04-vi.svg)

Ở chỗ nối, chỉ so hai công thức thì chưa đủ. Phải tính tỉ sai phân, và lên mỗi cấp lại tính lại từ đầu. Với vận tốc tại $0$, tỉ số là $\frac{f(h)}h$, bên trái bằng $h$, bên phải bằng $h^2$. Cả hai tiến về $0$, nên $f'(0)=0$. Với đạo hàm cấp hai, tỉ số là $\frac{f'(h)}h$, bên trái bằng $2$, bên phải bằng $3h$. Không có giới hạn chung, nên $f''(0)$ không tồn tại.

::: {.verse}
**Ở chỗ nối**

| Hai đường nối khít rồi,
| Hai vận tốc bằng nhau.
| Thế mà trà vẫn đổ,
| Hỏng ở cấp ngay sau.
|
| Cứ mỗi cấp một lần,
| Lấy tỉ số mà đo.
| Cấp một dù đã khớp,
| Cấp hai vẫn phải dò.
:::

## Về đến 0, hoặc mãi mãi không hết

Ta có thể đi tiếp. Đạo hàm của $f''$ là $f'''$, và vì các dấu phẩy chẳng mấy chốc khó đếm, từ khoảng cấp bốn trở đi người ta viết một con số trong ngoặc: $f^{(4)}$, và nói chung là $f^{(n)}$. Dấu ngoặc báo rằng đây không phải lũy thừa. Thử với hai hàm số:

| | $f$ | $f'$ | $f''$ | $f'''$ | $f^{(4)}$ |
|---|---:|---:|---:|---:|---:|
| một đa thức | $x^3-2x$ | $3x^2-2$ | $6x$ | $6$ | $0$ |
| một chia $x$ | $\frac1x$ | $-\frac1{x^2}$ | $\frac2{x^3}$ | $-\frac6{x^4}$ | $\frac{24}{x^5}$ |

Đa thức mỗi bước mất một bậc, và cuối cùng chẳng còn gì. Với $\frac1x$ thì ngược lại. Theo Chương 7.5, đạo hàm của $\frac1{x^n}$ là $-\frac n{x^{n+1}}$, nên mỗi bước mang thêm một thừa số, đầu tiên là $1$, rồi $2$, rồi $3$, kèm một dấu trừ mới. Nhờ đó đạo hàm cấp $n$ là $\frac{n!}{x^{n+1}}$, có dấu trừ nếu $n$ lẻ. Ở đây $n!$ nghĩa là $1\cdot2\cdot3\cdots n$.

Với tích, quy tắc hai dải được dùng hai lần. Từ $f'g+fg'$ ta được $f''g+f'g'$ và $f'g'+fg''$, cộng lại là

$$(fg)''=f''g+2f'g'+fg''.$$

Đó là các số $1,2,1$ của $(a+b)^2=a^2+2ab+b^2$. Ở đó $ab$ có mặt hai lần, một lần là $a\cdot b$, một lần là $b\cdot a$. Ở đây $f'g'$ cũng có mặt hai lần, vì $f$ có thể nhận dấu phẩy trước, mà $g$ cũng có thể.

## Một cái thang

Thế là trơn cũng có nhiều mức, và mỗi mức có tên. Hàm số trên một khoảng thuộc **lớp $C^0$** nếu liên tục. Hàm số thuộc lớp $C^1$ nếu có đạo hàm ở mọi điểm và đạo hàm ấy liên tục, thuộc lớp $C^2$ nếu đạo hàm cấp hai cũng như thế. Với mỗi $k$ ta lại có một lớp. Hàm nào thuộc $C^2$ thì cũng thuộc $C^1$, vì theo Chương 7.3, chỗ nào có đạo hàm cấp hai thì đạo hàm cấp một không có bước nhảy.

![Hình 5. Cái thang của độ trơn. Mỗi lần khởi hành của con la đứng ở nấc cao nhất mà lần ấy với tới.](figs/05-vi.svg)

Các lần khởi hành của con la cho thấy các nấc thật sự khác nhau. Lần thứ nhất chỉ thuộc $C^0$, lần thứ hai và thứ tư thuộc $C^1$ mà không thuộc $C^2$, lần thứ ba thuộc $C^2$ mà không thuộc $C^3$. Đa thức đứng cao hơn mọi nấc. Lấy đạo hàm bao nhiêu lần cũng được, và như thế gọi là $C^\infty$, hay **trơn**.

Vì sao phải đòi đạo hàm liên tục? Vì không phải lúc nào cũng được như vậy. Hàm số $x^2\sin\frac1x$ của Chương 7.3, với giá trị $0$ tại $0$, có đạo hàm ở mọi điểm, và tại $0$ đạo hàm bằng $0$. Tại mọi điểm khác, các quy tắc cho độ dốc $2x\sin\frac1x-\cos\frac1x$. (Đạo hàm của sin là cos, điều này Chương 16 sẽ chứng minh.) Ở gần $0$, số hạng thứ nhất rất nhỏ, còn số hạng thứ hai cứ đu đưa giữa $-1$ và $1$, hết lần này đến lần khác. Đạo hàm tồn tại ở mọi điểm mà vẫn không liên tục.

Tất cả những thứ ấy để làm gì? Lực sinh ra gia tốc chứ không sinh ra tốc độ, vì vậy vật lý được viết bằng đạo hàm cấp hai. Còn người đặt đường ray thì không được nối thẳng một đoạn thẳng vào một đường tròn. Vị trí và hướng đều khớp, nhưng độ cong bắt đầu đột ngột, và chén nào trên tàu cũng biết ngay. Vì thế người ta đặt ở giữa một đoạn mà độ cong tăng lên từng chút một.

## Con đường đã đi

![Hình 6. Từ chén trà đến cái thang.](figs/06-vi.svg)

Dưới chân đồi có hai cây cột bên đường, cách nhau một kilômét. Cạnh mỗi cột có một người thư ký ngồi trong chòi nhỏ, hễ xe trượt nào đi qua thì ghi giờ vào sổ, chính xác tới từng giây, rồi đánh điện báo cho người kia. Việc của họ chỉ có thế. Giữa hai cột là một khu rừng, đoạn đường trong ấy chẳng ai nhìn thấy. Giáo sư giơ chiếc chén không ra trước gió cho khô. Rồi ông hỏi người thư ký thứ hai, lúc ở trong rừng xe chạy nhanh bao nhiêu. Người thư ký nhìn hai con số chỉ giờ và mỉm cười. Ông ta biết được điều gì?

## Bí mật toán học

> **Đạo hàm cấp cao.** Cho $f$ khả vi trên một khoảng. Nếu $f'$ khả vi tại $a$ thì
> $$f''(a)=(f')'(a)$$
> là **đạo hàm cấp hai** của $f$ tại $a$. Tương tự, $f^{(n)}=\bigl(f^{(n-1)}\bigr)'$, và $f^{(0)}=f$.
>
> **Các lớp.** $f$ thuộc **lớp $C^k$** trên một khoảng nếu $f^{(k)}$ tồn tại tại mọi điểm của khoảng ấy và liên tục. $f$ gọi là **trơn**, hay thuộc lớp $C^\infty$, nếu điều đó đúng với mỗi $k$. Khi đó
> $$C^\infty\subseteq\dots\subseteq C^2\subseteq C^1\subseteq C^0,$$
> và mỗi bước từ $C^{k+1}$ sang $C^k$ đều có thêm những hàm số mới.

Dấu $\subseteq$ nghĩa là "nằm trong". Như thế, mỗi lớp nằm trong lớp ngay bên phải, còn các hàm trơn nằm trong tất cả.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đạo hàm cấp hai | Mặt trà nghiêng | Tốc độ thay đổi nhanh đến mức nào |
| $f^{(n)}$ | Các dấu phẩy, rồi một số trong ngoặc | Đi tiếp chừng nào còn đi được |
| $(fg)''$ | 1, 2, 1 | Quy tắc của tích, dùng hai lần |
| Chỗ nối | Chiếc quần của Oliver | Kiểm tra bằng tỉ sai phân ở mỗi cấp |
| Lớp $C^k$ | Cái thang của con la | Để nói một hàm số trơn đến mức nào |

## Thử nghĩ xem

1. Một xe trượt chạy $5$ mét trên giây và mặt trà phẳng. Bạn nói được gì về gia tốc? Còn nếu mặt trà phẳng trên một xe trượt đứng yên?
2. Hàm số $x\,|x|$ bằng $x^2$ ở bên phải $0$ và bằng $-x^2$ ở bên trái. Hàm này đứng ở nấc nào của cái thang?
3. Tìm đạo hàm cấp hai của $x^2\cdot x^3$, một lần bằng quy tắc của tích, một lần tính thẳng.

::: {.answers}
**Lời giải.** 1. Cả hai lần gia tốc đều bằng $0$. Trà không phân biệt được hai chiếc xe ấy. 2. Đạo hàm là $2x$ ở bên phải và $-2x$ ở bên trái. Tại $0$, tỉ sai phân là $\frac{h\,|h|}h=|h|$, tiến về $0$. Ta được $f'(x)=2\,|x|$ ở mọi điểm. Hàm này liên tục nhưng gãy tại $0$. Vậy $x\,|x|$ thuộc $C^1$ mà không thuộc $C^2$. 3. Quy tắc cho $2\cdot x^3+2\cdot2x\cdot3x^2+x^2\cdot6x=20x^3$. Tính thẳng: $x^5$ có đạo hàm $5x^4$, và đạo hàm của hàm này là $20x^3$.
:::

## Ghi chú lịch sử

**Tăng đều trong những khoảng thời gian bằng nhau.** Trong cuốn "Hai khoa học mới", Galileo Galilei định nghĩa chuyển động nhanh dần đều: trong những khoảng thời gian bằng nhau, tốc độ tăng thêm những lượng bằng nhau. Một nhân vật trong sách đề nghị cách khác, cho rằng tốc độ tăng theo *quãng đường* đã đi. Người kia đáp rằng như thế là sai, và chính tác giả cũng từng mắc sai lầm ấy một thời gian. Nói theo lời của ta, định nghĩa đúng bảo rằng đạo hàm của tốc độ không đổi. Nút bấc trên máng nước chuyển động đúng như vậy.

*Nguồn: Galileo Galilei, "Two New Sciences", bản dịch của H. Crew và A. de Salvio, Ngày thứ ba, Galileo and Einstein, University of Virginia.*

**Dấu phẩy và chữ cái.** Các dấu phẩy trong $f'$ và $f''$ là của Joseph-Louis Lagrange. Ông dùng chúng năm 1797 trong cuốn "Théorie des fonctions analytiques". Gottfried Wilhelm Leibniz thì đã viết $dx$ và $dy$ từ một bản thảo tháng 11 năm 1675, sớm hơn cả trăm năm. Ngày nay cả hai cách vẫn được dùng. Theo lối chữ cái của Leibniz, đạo hàm cấp hai viết là $\frac{d^2f}{dx^2}$. Dấu phẩy thì ngắn hơn, còn chữ cái cho biết đạo hàm được lấy theo biến nào.

*Nguồn: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor.*
