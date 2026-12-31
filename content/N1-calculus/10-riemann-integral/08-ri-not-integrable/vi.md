---
title: Cánh đồng không ai mua được
form: 2
quote: "Luống này bé thôi. Vậy mà tôi chưa lần nào nhổ cỏ cho xong."
by: "Giáo sư Abel, tay cầm bình tưới"
---

Chỗ cuối cùng trong danh sách của Sở Đường Bộ dài một mét và sâu một mét. Ở đó có hàng rào, có cái cổng cao bằng hộp giày, có một bình tưới. Chủ đất là giáo sư Abel. Chính ông đã ghi nó vào danh sách, vì muốn biết nó đáng giá bao nhiêu. "Luống cỏ thử của tôi đấy," ông nói, rồi nhờ mọi người xắn tay áo lên trước khi cúi xuống xem.

Cỏ ở luống này mọc theo một quy tắc. Chỗ nào có khoảng cách tới cổng, tính bằng mét, là một phân số, như $\frac12$, $\frac13$, $\frac23$ hay $\frac14$, và cả ở $0$ với ở $1$, thì có một ngọn cỏ dài một mét nằm từ mép đường vào tới hàng rào phía sau. Mọi chỗ khác là đất trống. Không cửa hàng nào bán thứ cỏ ấy, vì nó có chiều dài mà không có bề rộng. Một luống cỏ như vậy chỉ có thể nghĩ ra trong đầu.

Chiều sâu của phần xanh vì thế bằng $1$ ở mỗi phân số và bằng $0$ ở mọi chỗ còn lại. Quy tắc này gọi là **hàm số Dirichlet**. Bãi lầy cũng không có tích phân, nhưng ở đó chiều sâu lớn vô hạn. Luống này chỉ sâu một mét, nên đây là mảnh đất bị chặn đầu tiên không có tích phân, và truyện này cho thấy vì sao.

![Hình 1. Luống cỏ. Ở đây chỉ vẽ những phân số có mẫu số không quá 16. Thật ra phân số nào cũng có một ngọn cỏ, cả ở những chỗ trống gần 0 và gần 1.](figs/01-vi.svg)

Trước hết là chuyện hai cái tổng. Cả hai đều đã chia mét đất thành mười dải. Alice đặt đệm ở cọc đầu của mỗi dải, tức là ở $0$; $0{,}1$; $0{,}2$ và cứ thế. Đó đều là phân số, nên lần nào cô cũng đo được một mét. Còn Oliver không thích ngồi lên cọc. Từ mỗi cọc cậu nhích thêm một đoạn bằng đường chéo của viên gạch nhỏ có cạnh một xentimét. Đường chéo ấy dài $\sqrt2$ xentimét, khoảng $1{,}414$, mà từ Chương 1 ta đã biết $\sqrt2$ không phải phân số. Vậy đường chéo ấy, tính bằng mét, không phải phân số, và chỗ cậu ngồi cũng không phải phân số. Vì nếu cọc cộng đường chéo là một phân số thì ta trừ lại cái cọc, và riêng đường chéo cũng phải là phân số. Vậy là cả mười lần Oliver đều ngồi trên đất trống.

| Số dải bằng nhau | Alice ngồi ở | Tổng của cô | Oliver ngồi ở | Tổng của cậu |
|---:|---|---:|---|---:|
| 10 | đúng các cọc | 1 | quá cọc một đường chéo của viên gạch 1 cm | 0 |
| 100 | đúng các cọc | 1 | quá cọc một đường chéo của viên gạch 1 mm | 0 |
| 1000 | đúng các cọc | 1 | quá cọc một đường chéo của viên gạch 0,1 mm | 0 |

![Hình 2. Vẫn mười dải ấy với những chỗ ngồi khác nhau. Bên trái là tổng của Alice, bên phải là tổng của Oliver.](figs/02-vi.svg)

## Dải nào cũng có cả hai

"Thế thì phải cắm cọc dày hơn," bà Rood nói. Từ đầu tới giờ, hầu như ở mảnh đất nào cách ấy cũng có ích.

Ta thử lấy một dải hẹp, chẳng hạn từ $0{,}7135$ đến $0{,}7160$. Dải ấy có phân số $0{,}714$, nên có một ngọn cỏ. Bây giờ từ $0{,}714$ ta đi thêm một đường chéo của viên gạch có cạnh một phần mười milimét. Đoạn ấy dài khoảng $0{,}00014$ mét, nên ta vẫn còn ở trong dải, và đang đứng trên đất trống.

Dải nào cũng làm được như thế. Dải hẹp hơn thì ta lấy một phân số có nhiều chữ số sau dấu phẩy hơn, rồi lấy viên gạch nhỏ hơn.

Vậy với hàng cọc nào thì dải nào cũng có một chỗ sâu $0$ và một chỗ sâu $1$. Như thế cũng có nghĩa là chiều sâu nhảy ở mọi chỗ của luống, vì sát bên chỗ nào, gần đến đâu cũng được, cũng có cả cỏ lẫn đất trống. Ván của Alice không được sâu hơn chỗ nông nhất, nên nó chẳng có chút diện tích nào. Vải của bà Rood phải với tới chỗ sâu nhất, nên nó trải đến tận hàng rào phía sau. Với mọi hàng cọc,

$$\text{ván}=0,\qquad\text{vải}=1.$$

![Hình 3. Một dải hẹp nhìn qua kính lúp, rồi một dải hẹp hơn nằm trong đó nhìn qua kính mạnh hơn. Lần nào cũng thấy cả cỏ lẫn đất trống. Hình không vẽ hết mọi ngọn, những chỗ trông trống cũng có cỏ.](figs/03-vi.svg)

Bạn hãy nhớ lại cuộc cược. Có người đưa ra một độ chênh, và phải tìm được hàng cọc mà vải nhiều hơn ván chưa tới chừng ấy. Ở đây người ta chỉ cần đưa ra nửa mét vuông là thắng, vì cắm cọc kiểu gì thì phần còn ngờ cũng là cả một mét vuông. Vậy luống cỏ này **không khả tích**. Người của Sở Đường Bộ đã mang sẵn tờ khai. Đo từ trong thì luống cỏ không đáng xu nào, đo từ ngoài thì đáng ba xu, mà tờ khai không có dòng nào dành cho chuyện ấy.

## Từng ngọn một

"Một thứ như thế này thì trồng kiểu gì?" bà Rood hỏi.

Trồng từng ngọn một. Giáo sư có một danh sách xếp theo mẫu số: $0$, $1$, $\frac12$, $\frac13$, $\frac23$, $\frac14$, $\frac34$, $\frac15$ và cứ thế. Trong danh sách này, phân số nào rồi cũng đến lượt. Ngọn thứ nhất ông trồng mất một ngày, ngọn thứ hai nửa ngày, ngọn thứ ba một phần tư ngày, nên sau hai ngày thì trồng xong tất cả.

Giả sử ta ghé qua khi ông vừa trồng xong ngọn thứ năm. Lúc ấy luống cỏ trống trơn, trừ năm chỗ. Quanh mỗi chỗ ta cắm một dải rộng một milimét. Chỉ ở đó mới cần đến vải, và vải phủ nhiều nhất $5$ phần nghìn mét vuông. Dải hẹp hơn nữa thì vải ít hơn nữa, ai đòi ít đến đâu cũng được. Vậy luống cỏ lúc ấy có tích phân, và tích phân bằng $0$. Một nghìn ngọn cũng thế, và bao nhiêu ngọn cũng thế, miễn là số ngọn hữu hạn.

| Số ngọn cỏ đã trồng | 5 | 1000 | một triệu | tất cả |
|---|---:|---:|---:|---:|
| Tích phân | 0 | 0 | 0 | không có |

Trên đường đi, luống cỏ nào cũng đo được, và lần nào cũng ra một kết quả. Đến giới hạn thì luống cỏ lại không đo được. Vậy giới hạn của những hàm số có tích phân chưa chắc đã có tích phân.

![Hình 4. Luống cỏ sau 5, 12 và 40 ngọn, rồi sau khi trồng đủ. Ba lần đầu tích phân bằng 0, lần cuối thì không có. Luống cuối không vẽ ra được. Ô vuông xanh có vài vạch ở đây chỉ để thay cho nó.](figs/04-vi.svg)

## Những ngọn cỏ ngắn hơn

Ở luống thứ nhất chiều sâu nhảy khắp nơi. Có phải cứ vô hạn chỗ nhảy là mất tích phân không? Giáo sư còn một luống thứ hai, và luống ấy cho thấy không phải vậy. Ở đó mẫu số càng lớn thì ngọn cỏ càng ngắn. Ở $\frac12$ ngọn cỏ dài nửa mét, ở $\frac13$ và $\frac23$ dài một phần ba, ở $\frac57$ dài một phần bảy. Ở $0$ và ở $1$ nó dài một mét. Phân số phải rút gọn trước, nên $\frac24$ được tính là $\frac12$. Đó là **hàm số Thomae**. Ở đây chiều sâu cũng nhảy tại mọi phân số, vì ngọn cỏ nào cũng có chiều dài, mà sát bên nó, gần đến đâu cũng được, lại có đất trống.

Vậy mà với luống này lại thắng cược được. Ván vẫn bằng $0$ như trước. Giả sử có người đưa ra độ chênh một phần năm mét vuông. Có bao nhiêu ngọn cỏ dài hơn mười xentimét? Chỉ những ngọn có mẫu số từ $1$ đến $9$, tất cả là $29$ ngọn. Alice cắm cho mỗi ngọn một dải riêng, rộng ba milimét. Cộng hết các dải ấy lại, bề rộng nhiều nhất là $87$ milimét, và vải ở đó sâu nhiều nhất một mét. Trong phần còn lại của luống, không ngọn nào dài quá mười xentimét. Vậy vải có nhiều nhất

$$0{,}087\cdot1+1\cdot0{,}1=0{,}187$$

mét vuông, tức là chưa tới một phần năm.

![Hình 5. Luống thứ hai. Chỉ có 29 ngọn dài hơn mười xentimét. Mỗi ngọn có một dải hẹp, ở đây vẽ rộng hơn ba milimét, còn mọi chỗ khác chỉ cần một tấm vải thấp.](figs/05-vi.svg)

Ai đưa ra số nhỏ hơn thì cô kẻ một vạch thấp hơn mười xentimét. Kẻ ở đâu thì phía trên vạch cũng chỉ có hữu hạn ngọn cỏ, và hữu hạn dải thì muốn hẹp bao nhiêu cũng làm được. Vậy luống thứ hai có tích phân, và tích phân bằng $0$.

## Ruy băng

Hai luống khác nhau ở đâu? Cỏ của chúng nằm ở đúng những chỗ như nhau. Ta hãy xem trước đã, những chỗ ấy chiếm bao nhiêu đất.

Ta lấy danh sách của giáo sư và một cái kéo. Ngọn cỏ thứ nhất được một mẩu ruy băng rộng năm xentimét, đặt đè lên chỗ của nó trên mép đường. Ngọn thứ hai được mẩu rộng hai xentimét rưỡi, ngọn thứ ba được một nửa của mẩu ấy, và cứ thế. Phần còn thiếu để đủ mười xentimét lúc nào cũng bằng đúng mẩu vừa cắt, nên tất cả cộng lại không bao giờ quá mười. Và không phân số nào bị bỏ sót, vì phân số nào cũng đến lượt trong danh sách. Nếu bắt đầu bằng nửa xentimét thì cả thảy chỉ cần một xentimét ruy băng là phủ hết các phân số.

Một tập hợp những chỗ phủ được như thế, bằng một danh sách các mẩu ruy băng mà tổng bề rộng nhỏ tùy ý, gọi là tập **có độ đo 0**. Các phân số nằm chen nhau đến mức không dải nào tránh được chúng, vậy mà chúng có độ đo 0. Với cả một mét đất thì không làm thế được: các mẩu ruy băng phủ kín nó phải rộng tổng cộng ít nhất một mét. Nghe thì tự nhiên, nhưng khi có vô hạn mẩu ruy băng thì điều ấy phải chứng minh, và ở đây ta tạm tin.

![Hình 6. Ruy băng cho những ngọn cỏ đầu danh sách, mẩu sau rộng bằng nửa mẩu trước. Xếp liền nhau, chúng không bao giờ quá mười xentimét.](figs/06-vi.svg)

Bây giờ ta hỏi ở mỗi luống, chiều sâu nhảy ở đâu. Ở luống thứ nhất nó nhảy khắp nơi. Ở luống thứ hai nó nhảy tại các ngọn cỏ, còn tại một chỗ trống thì không. Chỉ có $29$ ngọn dài hơn mười xentimét, nên trong số đó có một ngọn gần chỗ trống ấy nhất. Gần hơn nữa thì ngọn nào cũng ngắn hơn. Với những ngọn dài hơn một xentimét, hay dài hơn một milimét, cũng vậy. Thế nên càng sát chỗ trống, cỏ càng ngắn, ngắn bao nhiêu cũng được, và ở đó không có chỗ nhảy.

Chính điều này quyết định. Henri Lebesgue đã chứng minh: **một mảnh đất bị chặn có tích phân khi và chỉ khi tập hợp những chỗ chiều sâu bị nhảy có độ đo 0.** Muốn chứng minh thì cần nhiều hơn những gì chương này có, nên đây là điều thứ hai mà ta tạm tin.

| Mảnh đất | Chiều sâu nhảy ở đâu | Độ đo 0? | Tích phân? |
|---|---|---|---|
| Cánh đồng bên sông | không đâu cả | phải | có |
| Luống có những ngọn ngắn | ở mỗi phân số | phải | có |
| Luống có những ngọn dài đủ | khắp nơi | không phải | không |

::: {.verse}
**Luống cỏ thử**

| Nửa đường một ngọn cỏ non,
| phần ba hai ngọn, đếm còn rất lâu.
| Dẫu cho hai ngọn sát nhau,
| giữa hai ngọn ấy vẫn màu cỏ xanh.
|
| Cậu ngồi, đất trống vắng tanh,
| cô ngồi, cả luống lại thành cỏ đầy.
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
> **Độ đo 0.** Tập hợp $A$ các số thực có độ đo 0 nếu với mỗi $\varepsilon>0$ có một danh sách hữu hạn hoặc vô hạn các khoảng mở phủ $A$ mà tổng độ dài nhỏ hơn $\varepsilon$.
>
> **Tiêu chuẩn Lebesgue** (không chứng minh). Một hàm số bị chặn trên $[a;b]$ khả tích khi và chỉ khi tập hợp các điểm gián đoạn của nó có độ đo 0.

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
| Độ đo 0 | Ruy băng, mẩu sau bằng nửa mẩu trước | Đo xem một tập hợp chiếm bao nhiêu chỗ |
| Tiêu chuẩn Lebesgue | Hỏi xem chiều sâu nhảy ở đâu | Không cắm cọc cũng biết có tích phân hay không |

## Thử nghĩ xem

1. Ở luống thứ ba, ngọn cỏ tại phân số $x$ dài $x$ mét, còn những chỗ khác không có gì mọc. Với mười dải bằng nhau, ván và vải bằng bao nhiêu? Thêm dải thì có thắng cược được không?
2. Hãy phủ các chỗ $1,\frac12,\frac13,\frac14,\dots$ bằng hữu hạn mẩu ruy băng rộng tổng cộng chưa tới mười xentimét. *Gợi ý: một mẩu có thể phủ gần hết.*
3. Tại các chỗ $1,\frac12,\frac13,\frac14,\dots$ có ngọn cỏ dài một mét, còn mọi chỗ khác từ $0$ đến $1$ thì trống. Luống này có tích phân không?

::: {.answers}
**Lời giải.** 1. Ván bằng $0$. Vải bằng $\frac1{10}\left(\frac1{10}+\frac2{10}+\dots+\frac{10}{10}\right)=0{,}55$. Với $n$ dải bằng nhau, vải bằng $\frac{n+1}{2n}$. Hàng cọc nào thì vải cũng phủ cả tam giác nằm dưới đường $y=x$, nên vải ít nhất bằng $\frac12$, và không thắng cược được. 2. Một mẩu từ $-1$ đến $51$ milimét phủ chỗ $\frac1{20}$ mét và mọi chỗ sau nó. Với $19$ chỗ còn lại, lấy những mẩu rộng hai milimét. Cộng lại là $52+38=90$ milimét. 3. Có. Chiều sâu nhảy tại các chỗ ấy và tại $0$. Thêm một mẩu ruy băng cho $0$ là đủ, nên đây là tập có độ đo 0. Ván bằng $0$, vậy tích phân bằng $0$.
:::

## Ghi chú lịch sử

**Một hàm số không có tích phân.** Năm 1829 Peter Lejeune Dirichlet công bố một bài báo bằng tiếng Pháp về các chuỗi lượng giác. Gần cuối bài, ông mô tả một hàm số nhận một giá trị cố định $c$ khi $x$ hữu tỉ và một giá trị cố định khác, $d$, khi $x$ vô tỉ. Ông nói rằng với hàm số ấy, các tích phân trong chuỗi của ông mất hết ý nghĩa. Henri Lebesgue dạy ở trường Lycée Centrale tại Nancy từ năm 1899 đến năm 1902. Trong những năm ấy ông xây dựng lý thuyết độ đo và một tích phân mới, mở rộng tích phân của Riemann. Ông trình luận án "Intégrale, longueur, aire" (Tích phân, độ dài, diện tích) ở Paris năm 1902. Luận án dài 130 trang và được in ở Milano ngay trong năm đó.

*Nguồn: P. G. Lejeune Dirichlet, "Sur la convergence des séries trigonométriques qui servent à représenter une fonction arbitraire entre des limites données", Crelle's Journal, 1829, bản chép lại ở arXiv:0806.1294; J. J. O'Connor và E. F. Robertson, "Henri Léon Lebesgue", MacTutor History of Mathematics.*
