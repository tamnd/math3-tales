---
title: Cánh đồng không ai mua được
form: 2
quote: "Luống này bé thôi. Vậy mà tôi chưa lần nào nhổ cỏ cho xong."
by: "Giáo sư Abel, tay cầm bình tưới"
---

Chỗ cuối cùng trong danh sách dài một mét và sâu một mét. Ở đó có hàng rào, có cái cổng cao bằng hộp giày, có một bình tưới, và chủ đất là Giáo sư Abel. "Luống cỏ thử của tôi đấy," ông nói, rồi nhờ mọi người xắn tay áo lên trước khi cúi xuống xem.

Đứng ngoài đường thì thấy cả luống xanh rì. Lại gần mới thấy cỏ ở đây mọc có thứ tự. Chỗ nào cách cổng một phân số của mét, như $\frac12$, $\frac13$, $\frac23$ hay $\frac14$, và cả ở $0$ với ở $1$, thì có một ngọn cỏ dài một mét nằm từ mép đường vào tới hàng rào phía sau. Mọi chỗ khác là đất trống. Không cửa hàng nào bán thứ cỏ ấy, vì nó có chiều dài mà không có bề rộng. Vậy đây là một luống cỏ để nghĩ, và muốn nhổ cỏ thì cũng chỉ nhổ được trong đầu.

Chiều sâu của phần xanh vì thế bằng $1$ ở mỗi phân số và bằng $0$ ở mọi chỗ còn lại. Quy tắc này gọi là **hàm số Dirichlet**. Dọc con sông của chúng ta, đây là mảnh đất đầu tiên không có tích phân.

![Hình 1. Luống cỏ. Ở đây chỉ vẽ những phân số có mẫu số không quá 16. Thật ra phân số nào cũng có một ngọn cỏ.](figs/01-vi.svg)

Trước hết là chuyện hai cái tổng. Cả hai bạn đều chia mét đất thành mười dải. Alice đặt đệm ở cọc đầu của mỗi dải, tức là ở $0$; $0{,}1$; $0{,}2$ và cứ thế. Đó đều là phân số, nên lần nào cô cũng đo được một mét. Còn Oliver không thích ngồi lên cọc. Từ mỗi cọc cậu nhích thêm một đoạn bằng đường chéo của viên gạch nhỏ có cạnh một xentimét. Đường chéo ấy dài $\sqrt2$ xentimét, khoảng $1{,}414$, mà $\sqrt2$ thì không phải phân số. Thế nên chỗ cậu ngồi cũng không phải phân số. Vì nếu cọc cộng đường chéo là một phân số thì ta trừ lại cái cọc, và riêng đường chéo cũng phải là phân số. Vậy là cả mười lần Oliver đều ngồi trên đất trống.

| Số dải bằng nhau | Alice ngồi ở | Tổng của cô | Oliver ngồi ở | Tổng của cậu |
|---:|---|---:|---|---:|
| 10 | đúng các cọc | 1 | quá cọc một đường chéo của viên gạch 1 cm | 0 |
| 100 | đúng các cọc | 1 | quá cọc một đường chéo của viên gạch 1 mm | 0 |
| 1000 | đúng các cọc | 1 | quá cọc một đường chéo của viên gạch 0,1 mm | 0 |

![Hình 2. Vẫn mười dải ấy với những chỗ ngồi khác nhau. Bên trái là tổng của Alice, bên phải là tổng của Oliver.](figs/02-vi.svg)

## Dải nào cũng có cả hai

"Thế thì phải cắm cọc dày hơn," bà Rood nói. Từ đầu tới giờ, ở mảnh đất nào cách ấy cũng có ích.

Nhưng ta hãy lấy một dải bất kỳ, hẹp đến đâu cũng được. Trong nó có phân số. Nếu dải rộng hơn hai phần nghìn mét thì ít nhất hai vạch phần nghìn rơi vào đó, vì các vạch ấy chỉ cách nhau một phần nghìn. Nếu dải hẹp hơn thì ta lấy vạch phần triệu, hay vạch nào dày hơn nữa. Và trong nó có chỗ trống. Từ phân số bên trái trong hai phân số ấy, ta đi thêm một đường chéo của viên gạch, và viên gạch có thể nhỏ đến mức ta vẫn còn ở trong dải.

Vậy với hàng cọc nào thì dải nào cũng có một chỗ sâu $0$ và một chỗ sâu $1$. Ván của Alice không được sâu hơn chỗ nông nhất, nên nó chẳng có chút diện tích nào. Vải của bà Rood phải với tới chỗ sâu nhất, nên nó trải đến tận hàng rào phía sau. Với mọi hàng cọc,

$$\text{ván}=0,\qquad\text{vải}=1.$$

![Hình 3. Một dải hẹp nhìn qua kính lúp, rồi một dải hẹp hơn nằm trong đó nhìn qua kính mạnh hơn. Lần nào cũng thấy cả cỏ lẫn đất trống.](figs/03-vi.svg)

Bạn hãy nhớ lại cuộc cược. Có người nói ra một độ chênh, và phải tìm được hàng cọc mà vải hơn ván ít hơn chừng ấy. Ở đây người ta chỉ cần nói nửa mét vuông là thắng, vì cắm cọc kiểu gì thì phần còn ngờ cũng là cả một mét vuông. Vậy luống cỏ này **không khả tích**. Người của Sở Đường Bộ đã mang sẵn tờ khai. Đo từ trong thì luống cỏ không đáng xu nào, đo từ ngoài thì đáng ba xu, mà tờ khai không có dòng nào dành cho chuyện ấy.

## Từng ngọn một

"Một thứ như thế này thì trồng kiểu gì?" bà Rood hỏi.

Trồng từng ngọn một. Giáo sư có một danh sách xếp theo mẫu số: $0$, $1$, $\frac12$, $\frac13$, $\frac23$, $\frac14$, $\frac34$, $\frac15$ và cứ thế. Trong danh sách này, phân số nào rồi cũng đến lượt. Ngọn thứ nhất ông trồng mất một ngày, ngọn thứ hai nửa ngày, ngọn thứ ba một phần tư ngày, nên sau hai ngày thì trồng xong tất cả.

Giả sử ta ghé qua khi ông vừa trồng xong ngọn thứ năm. Lúc ấy luống cỏ trống trơn, trừ năm chỗ. Quanh mỗi chỗ ta cắm một dải rộng một milimét. Chỉ ở đó mới cần đến vải, và vải phủ nhiều nhất $5$ phần nghìn mét vuông. Dải hẹp hơn nữa thì vải ít hơn nữa, ai đòi ít đến đâu cũng được. Vậy luống cỏ lúc ấy có tích phân, và tích phân bằng $0$. Một nghìn ngọn cũng thế, và bao nhiêu ngọn cũng thế, miễn là số ngọn hữu hạn.

| Số ngọn cỏ đã trồng | 5 | 1000 | một triệu | tất cả |
|---|---:|---:|---:|---:|
| Tích phân | 0 | 0 | 0 | không có |

Trên đường đi, luống cỏ nào cũng đo được, và lần nào cũng ra một kết quả. Luống cỏ hiện ra ở giới hạn thì không đo được. Vậy giới hạn của những hàm số có tích phân chưa chắc đã có tích phân.

![Hình 4. Luống cỏ sau 5, 12 và 40 ngọn, rồi sau khi trồng đủ. Ba lần đầu tích phân bằng 0, lần cuối thì không có. Luống cuối không vẽ ra được, màu xanh ở đây chỉ để thay cho nó.](figs/04-vi.svg)

## Những ngọn cỏ ngắn hơn

Hay là tại có quá nhiều chỗ nhảy? Ở mỗi phân số chiều sâu nhảy lên một mét rồi lại rơi xuống, mà phân số thì vô hạn. Giáo sư còn một luống thứ hai, và luống ấy cho thấy không phải vậy. Ở đó mẫu số càng lớn thì ngọn cỏ càng ngắn. Ở $\frac12$ ngọn cỏ dài nửa mét, ở $\frac13$ và $\frac23$ dài một phần ba, ở $\frac57$ dài một phần bảy. Ở $0$ và ở $1$ nó dài một mét. Phân số phải rút gọn trước, nên $\frac24$ được tính là $\frac12$. Đó là **hàm số Thomae**. Ở đây chiều sâu cũng nhảy tại mọi phân số, vì ngọn cỏ nào cũng có chiều dài, mà sát bên nó, gần đến đâu cũng được, lại có đất trống.

Vậy mà với luống này lại thắng cược được. Ván vẫn bằng $0$ như trước. Giả sử có người nói một phần năm mét vuông. Có bao nhiêu ngọn cỏ dài hơn mười xentimét? Chỉ những ngọn có mẫu số từ $1$ đến $9$, tất cả là $29$ ngọn. Alice cắm cho mỗi ngọn một dải riêng, rộng ba milimét. Cộng hết các dải ấy lại, bề rộng nhiều nhất là $87$ milimét, và vải ở đó sâu nhiều nhất một mét. Trong phần còn lại của luống, không ngọn nào dài quá mười xentimét. Vậy vải có nhiều nhất

$$0{,}087\cdot1+1\cdot0{,}1=0{,}187$$

mét vuông, tức là chưa tới một phần năm.

![Hình 5. Luống thứ hai. Chỉ có 29 ngọn dài hơn mười xentimét. Mỗi ngọn có một dải hẹp, ở đây vẽ rộng hơn ba milimét, còn mọi chỗ khác chỉ cần một tấm vải thấp.](figs/05-vi.svg)

Ai nói số nhỏ hơn thì cô kẻ một vạch thấp hơn mười xentimét. Kẻ ở đâu thì phía trên vạch cũng chỉ có hữu hạn ngọn cỏ, và hữu hạn dải thì muốn hẹp bao nhiêu cũng làm được. Vậy luống thứ hai có tích phân, và tích phân bằng $0$.

## Ruy băng

Hai luống khác nhau ở đâu? Cỏ của chúng nằm ở đúng những chỗ như nhau. Ta hãy xem trước đã, những chỗ ấy chiếm bao nhiêu đất.

Ta lấy danh sách của giáo sư và một cái kéo. Ngọn cỏ thứ nhất được một mẩu ruy băng rộng năm xentimét, đặt đè lên chỗ của nó trên mép đường. Ngọn thứ hai được mẩu rộng hai xentimét rưỡi, ngọn thứ ba được một nửa của mẩu ấy, và cứ thế. Phần còn thiếu để đủ mười xentimét lúc nào cũng bằng đúng mẩu vừa cắt, nên tất cả cộng lại không bao giờ quá mười. Và không phân số nào bị bỏ sót, vì phân số nào cũng đến lượt trong danh sách. Nếu bắt đầu bằng nửa xentimét thì cả thảy chỉ cần một xentimét ruy băng là phủ hết các phân số.

Một tập hợp những chỗ phủ được như thế, bằng một danh sách các mẩu ruy băng mà tổng bề rộng nhỏ tùy ý, gọi là tập **có độ đo không**. Các phân số nằm chen nhau đến mức không dải nào tránh được chúng, vậy mà chúng có độ đo không. Với cả một mét đất thì không làm thế được: các mẩu ruy băng phủ kín nó phải rộng tổng cộng ít nhất một mét. Nghe thì tự nhiên, nhưng khi có vô hạn mẩu ruy băng thì điều ấy phải chứng minh, và ở đây ta tạm tin.

![Hình 6. Ruy băng cho những ngọn cỏ đầu danh sách, mẩu sau rộng bằng nửa mẩu trước. Xếp liền nhau, chúng không bao giờ quá mười xentimét.](figs/06-vi.svg)

Bây giờ ta hỏi ở mỗi luống, chiều sâu nhảy ở đâu. Ở luống thứ hai nó nhảy tại các ngọn cỏ. Tại một chỗ trống thì không. Lấy chỗ $\frac{\sqrt2}2$, khoảng $0{,}7071$. Ngọn cỏ dài hơn mười xentimét ở gần nhất nằm tại $\frac57$, cách đó hơn bảy milimét. Vậy trong vòng bảy milimét không có gì dài quá mười xentimét. Đổi mười xentimét thành một xentimét hay một milimét thì cũng tìm được một khoảng cách như thế, vì chỉ có hữu hạn ngọn cỏ dài hơn. Còn ở luống thứ nhất, sát mỗi chỗ trống, gần đến đâu cũng được, đều có những ngọn dài đủ một mét. Ở đó chiều sâu nhảy khắp nơi.

Chính điều này quyết định. Henri Lebesgue đã chứng minh: **một mảnh đất bị chặn có tích phân khi và chỉ khi tập hợp những chỗ chiều sâu bị nhảy có độ đo không.** Muốn chứng minh thì cần nhiều hơn những gì chương này có, nên đây là điều thứ hai mà ta tạm tin.

| Mảnh đất | Chiều sâu nhảy ở đâu | Độ đo không? | Tích phân? |
|---|---|---|---|
| Cánh đồng bên sông | không đâu cả | đúng | có |
| Bờ đất chỉ đi lên, có bậc | ở một danh sách các chỗ | đúng | có |
| Luống có những ngọn ngắn | ở mỗi phân số | đúng | có |
| Luống có những ngọn dài đủ | khắp nơi | không | không |

Ở dòng thứ hai, các bậc xếp được thành danh sách vì cả bờ đất chỉ cao lên hữu hạn. Chỉ có hữu hạn bậc cao hơn một mét, chỉ có hữu hạn bậc cao hơn một xentimét, và cứ thế. Mà cái gì xếp được thành danh sách thì phủ được bằng ruy băng.

::: {.verse}
**Luống cỏ thử**

| Nửa đường một ngọn cỏ non,
| phần ba hai ngọn, đếm còn rất xa.
| Sát nhau mấy cũng chen ra
| giữa hai ngọn ấy lại là ngọn xanh.
|
| Cậu ngồi đất trống tay không,
| cô ngồi ngọn cỏ, đo xong đủ đầy.
| Dải kia dẫu mỏng như dây,
| cũng còn ngọn cỏ, cũng bày đất trơ.
:::

## Con đường đã đi

![Hình 7. Một câu hỏi, hai câu trả lời. Cả hai luống đều có cỏ ở mỗi phân số, chỉ khác nhau ở những chỗ chiều sâu bị nhảy.](figs/07-vi.svg)

Người của Sở Đường Bộ ghi "không bán" bên cạnh chỗ cuối cùng, và thế là xong danh sách. Rồi ông nhấc thử chồng giấy trên tay. Ở Sở sẽ chẳng ai đọc đâu, ông nói. Họ muốn thấy tất cả chuyện này trên một mặt bàn, bằng những thứ cầm lên được. Nhưng kiếm đâu ra một bờ sông đặt vừa mặt bàn?

## Bí mật toán học

> **Hàm số Dirichlet.** Đặt $D(x)=1$ nếu $x$ là số hữu tỉ và $D(x)=0$ nếu $x$ là số vô tỉ. Với $a<b$ và mọi phân hoạch $P$ của $[a;b]$,
>
> $$L(D,P)=0,\qquad U(D,P)=b-a.$$
>
> Vậy $D$ không khả tích trên $[a;b]$.
>
> **Độ đo không.** Tập hợp $A$ các số thực có độ đo không nếu với mỗi $\varepsilon>0$ có một danh sách hữu hạn hoặc vô hạn các khoảng mở phủ $A$ mà tổng độ dài nhỏ hơn $\varepsilon$.
>
> **Tiêu chuẩn Lebesgue** (không chứng minh). Một hàm số bị chặn trên $[a;b]$ khả tích khi và chỉ khi tập hợp các điểm gián đoạn của nó có độ đo không.

Cách đọc các ký hiệu: số hữu tỉ là các phân số, số vô tỉ là mọi số còn lại. $L$ và $U$ là ván và vải. Các khoảng là những mẩu ruy băng, $\varepsilon$ là lượng ruy băng được phép dùng. Với một danh sách $a_1,a_2,a_3,\dots$, ta cho $a_n$ một khoảng dài $\frac{\varepsilon}{2^{n+1}}$. Khi ấy tổng nhiều nhất là $\frac\varepsilon2$.

**Luống cỏ còn cho thấy gì.** Trên $[0;1]$ ta lấy các dải bằng nhau và luôn chọn đầu phải. Khi ấy tổng Riemann nào của $D$ cũng bằng $1$. Vậy các tổng này có giới hạn, dù $D$ không có tích phân. Lại đặt $f=2D-1$. Nó bằng $1$ tại các số hữu tỉ, bằng $-1$ tại các số khác, và không khả tích vì cùng một lý do như $D$. Nhưng $|f|$ bằng $1$ ở khắp nơi và có tích phân bằng $1$.

**Cần điều kiện bị chặn.** Đặt $g(x)=\frac1x$ với $0<x\le1$ và $g(0)=0$. Nó chỉ nhảy tại $0$. Nhưng trong dải đầu tiên, từ $0$ đến $x_1$, ta có thể chọn điểm $\frac{x_1}K$, và riêng dải này đã cho

$$\frac K{x_1}\cdot x_1=K,$$

lớn bao nhiêu cũng được. Không tấm vải nào đủ sâu, nên không có tích phân theo nghĩa của chương này.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm số Dirichlet | Dải nào cũng có cả cỏ lẫn đất trống | Biết rằng hàm số bị chặn chưa chắc có tích phân |
| Giới hạn có thể làm mất tích phân | Từng ngọn một, rồi tất cả | Không đổi chỗ giới hạn và tích phân khi chưa có lý do |
| Hàm số Thomae | 29 ngọn dài trong những dải hẹp | Vô hạn chỗ nhảy vẫn có thể vô hại |
| Độ đo không | Ruy băng, mẩu sau bằng nửa mẩu trước | Đo xem một tập hợp chiếm bao nhiêu chỗ |
| Tiêu chuẩn Lebesgue | Hỏi xem chiều sâu nhảy ở đâu | Không cắm cọc cũng biết có tích phân hay không |

## Thử nghĩ xem

1. Ở luống thứ ba, ngọn cỏ tại phân số $x$ dài $x$ mét, còn những chỗ khác không có gì mọc. Với mười dải bằng nhau, ván và vải bằng bao nhiêu? Thêm dải thì có thắng cược được không?
2. Hãy phủ các chỗ $1,\frac12,\frac13,\frac14,\dots$ bằng hữu hạn mẩu ruy băng rộng tổng cộng chưa tới mười xentimét. *Gợi ý: một mẩu có thể phủ gần hết.*
3. Tại các chỗ $1,\frac12,\frac13,\frac14,\dots$ có ngọn cỏ dài một mét, còn mọi chỗ khác từ $0$ đến $1$ thì trống. Luống này có tích phân không?

::: {.answers}
**Lời giải.** 1. Ván bằng $0$. Vải bằng $\frac1{10}\left(\frac1{10}+\frac2{10}+\dots+\frac{10}{10}\right)=0{,}55$. Với $n$ dải bằng nhau, vải bằng $\frac{n+1}{2n}$. Hàng cọc nào thì vải cũng phủ cả tam giác nằm dưới đường $y=x$, nên vải ít nhất bằng $\frac12$, và không thắng cược được. 2. Một mẩu từ $-1$ đến $51$ milimét phủ chỗ $\frac1{20}$ mét và mọi chỗ sau nó. Với $19$ chỗ còn lại, lấy những mẩu rộng hai milimét. Cộng lại là $52+38=90$ milimét. 3. Có. Chiều sâu nhảy tại các chỗ ấy và tại $0$. Thêm một mẩu ruy băng cho $0$ là đủ, nên đây là tập có độ đo không. Ván bằng $0$, vậy tích phân bằng $0$.
:::

## Ghi chú lịch sử

**Một thầy giáo ở Nancy.** Năm 1837 Peter Lejeune Dirichlet viết ra thế nào là một hàm số. Ông cho ví dụ một hàm số trên đoạn từ $0$ đến $1$ gián đoạn tại mọi điểm. Trong ví dụ của ông, các số hữu tỉ nhận giá trị $0$, còn các số vô tỉ nhận giá trị $1$. Henri Lebesgue dạy ở trường Lycée Centrale tại Nancy từ năm 1899 đến năm 1902. Trong những năm ấy ông xây dựng lý thuyết độ đo và một tích phân mới, mở rộng tích phân của Riemann. Ông trình luận án "Intégrale, longueur, aire" (Tích phân, độ dài, diện tích) ở Paris năm 1902. Luận án dài 130 trang và được in ở Milano ngay trong năm đó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The function concept" và "Henri Léon Lebesgue", MacTutor History of Mathematics.*
