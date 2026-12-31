---
title: Cầu thang và ngọn đồi
form: 2
quote: "Chỗ sai tôi không vứt đi đâu cả. Tôi xếp hết vào một thùng, rồi xem nó cao đến đâu."
by: "Oliver, đi dọn sau lưng bà Rood"
---

Oliver không chịu được cảnh đồ thừa vương vãi. Hễ bà Rood trải một tấm vải trùm lên một tấm ván của Alice là lại có một mẩu vải thừa ra ngoài ván, và cuối ngày những mẩu ấy nằm rải khắp cánh đồng. Cậu mang theo một cái thùng để đựng. Hóa ra trên xe chẳng có món nào được việc bằng cái thùng ấy.

Cánh đồng thứ hai trong danh sách của Sở Đường Bộ tên là Đồng Bậc Thang. Mặt đường dài $60$ mét, còn phía sông thì đất bị nước gặm thành ba bậc. Trong $20$ mét đầu, đất sâu $10$ mét. Tiếp theo đất sâu $25$ mét, và từ mét thứ $45$ trở đi thì sâu $40$ mét. Ngay tại chỗ gãy bậc ta lấy chiều sâu lớn hơn. Alice đặt ván ở trong, bà Rood trải vải ở ngoài, và muốn ký giấy thì phải thắng cuộc cược: giáo sư Abel đưa ra độ chênh nào cũng phải có một hàng cọc mà vải nhiều hơn ván chưa tới chừng ấy. Thắng được thì có đúng một diện tích nằm giữa mọi tấm ván và mọi tấm vải, gọi là tích phân. Mà ở các bậc thì mép đất nhảy vọt. Cược ở đây liệu có thắng được không?

## Cái thùng

Họ cắm mười mét một cọc, rồi Oliver đi nhặt những mẩu thừa. Phần lớn các dải có ván và vải như nhau. Chỉ dải từ $10$ đến $20$ và dải từ $40$ đến $50$ là có chỗ gãy bậc, ở bên trong hay ở ngay đầu dải, và ở đó có một mẩu cao $15$ mét thừa ra.

| Dải | Ván | Vải | Mẩu thừa cao |
|---|---:|---:|---:|
| 0 đến 10 | 10 | 10 | 0 |
| 10 đến 20 | 10 | 25 | 15 |
| 20 đến 30, 30 đến 40 | 25 | 25 | 0 |
| 40 đến 50 | 25 | 40 | 15 |
| 50 đến 60 | 40 | 40 | 0 |

Mẩu nào cũng rộng bằng một dải, tức là $10$ mét. Oliver đẩy ngang chúng vào thùng, không nhấc lên hạ xuống gì cả, thế mà chúng nằm chồng khít lên nhau, vì mẩu thứ nhất đi từ mức $10$ mét đến mức $25$ mét, còn mẩu thứ hai bắt đầu đúng từ đó. Thùng đầy thì rộng $10$ mét, cao $30$ mét. Vậy phần còn ngờ là $300$ mét vuông.

![Hình 1. Những mẩu thừa ở Đồng Bậc Thang được đẩy ngang vào thùng. Thùng rộng bằng một dải, cao bằng quãng từ chiều sâu đầu tiên đến chiều sâu cuối cùng.](figs/01-vi.svg)

Ta thử xem vì sao cái thùng lại vừa như thế. Đi từ cổng đến đầu kia cánh đồng này, chiều sâu không lúc nào giảm. Vì vậy trong mỗi dải, ván sâu bằng đất ở cọc trái, vải sâu bằng đất ở cọc phải, và mẩu này kết thúc ở đâu thì mẩu sau bắt đầu ở đó. Chia bao nhiêu dải cũng thế. Thùng luôn đi từ chiều sâu đầu tiên đến chiều sâu cuối cùng, từ $10$ đến $40$ mét, không cao hơn. Chỉ có bề rộng của thùng thay đổi, vì đó là bề rộng của một dải.

| Số dải bằng nhau | Thùng rộng | Thùng cao | Phần còn ngờ |
|---:|---:|---:|---:|
| 6 | 10 | 30 | 300 |
| 60 | 1 | 30 | 30 |
| 600 | 0,1 | 30 | 3 |

Với $n$ dải thì thùng có $30\cdot\frac{60}n=\frac{1800}n$ mét vuông. Giáo sư nói một mét vuông thì $1801$ dải là đủ. Ông nói ít hơn thì cô chia thêm dải. Thế là thắng cược. Ta chẳng cần công thức nào của con sông, chỉ cần một điều: **nếu chiều sâu không lúc nào giảm, hoặc không lúc nào tăng, thì mọi mẩu thừa xếp vừa một thùng, và càng nhiều dải thì thùng càng hẹp, muốn hẹp đến đâu cũng được.** Nếu chiều sâu không lúc nào tăng thì ta đi dọc đường từ đầu kia lại. Một mép đất như thế gọi là **đơn điệu**.

![Hình 2. Cái thùng khi có 6, 12 và 24 dải. Chiều cao giữ nguyên, bề rộng tiến về 0.](figs/02-vi.svg)

Mấy chỗ gãy bậc chẳng gây hại gì. Có vô số bậc cũng vẫn được. Bà Rood có một góc đất dài một mét, giữ lại để cho khách xem. Từ $\frac12$ đến $1$ đất sâu một mét, từ $\frac13$ đến $\frac12$ sâu nửa mét, từ $\frac14$ đến $\frac13$ sâu một phần ba mét, và cứ thế về phía cổng. Ngay tại cổng thì chiều sâu bằng $0$. Cầu thang này không có bậc đầu tiên: bạn đứng ở bậc nào thì phía gần cổng vẫn còn những bậc nữa. Nhưng chiều sâu không lúc nào giảm, và luôn nằm giữa $0$ và $1$. Vậy với $n$ dải thì thùng cao một mét, rộng $\frac1n$ mét, và ở đây cũng thắng cược.

![Hình 3. Cầu thang có vô số bậc. Càng về bên trái bậc càng thấp, càng hẹp, mà mọi mẩu thừa vẫn xếp vừa một thùng.](figs/03-vi.svg)

## Ngọn đồi

Chỗ thứ ba trong danh sách là khu vườn bên kia đường. Vườn dài $60$ mét, và ở chỗ cách đầu bên trái $x$ mét thì sâu $\frac{x(60-x)}{100}$ mét. Trên bản vẽ, mép vườn trông như một ngọn đồi: chiều sâu tăng từ $0$ lên $9$ mét rồi lại giảm về $0$. Chia sáu dải thì các mẩu thừa cao $5,3,1,1,3$ và $5$ mét.

Một thùng không đủ nữa, vì trên đường đi xuống các mẩu sẽ nằm đè lên chỗ của những mẩu cũ. Oliver lấy thêm thùng thứ hai, một thùng cho lúc lên, một thùng cho lúc xuống. Thùng nào cũng cao $9$ mét.

Chia sáu dải thì có một cọc đứng đúng chỗ đổi chiều. Chia năm dải thì không: dải thứ ba đi từ mét $24$ đến mét $36$, và chỗ đổi chiều ở mét $30$ nằm bên trong. Hai đầu dải này đất sâu $8{,}64$ mét, ở giữa sâu $9$ mét. Vậy thùng cho lúc lên còn trống một khe $0{,}36$ mét, thùng cho lúc xuống cũng thế. Mẩu thừa cao $0{,}36$ mét, chỉ cần một trong hai khe ấy. Nếu hai khe không bằng nhau thì mẩu thừa cao bằng khe lớn hơn, và nằm vừa ở đó. Vậy chỗ đổi chiều nằm trong một dải cũng chẳng hại gì. Mép đất đổi chiều hai lần thì cần ba thùng, đổi chiều mười lần thì cần mười một thùng, và miễn là số lần đổi chiều hữu hạn thì thắng cược.

![Hình 4. Khu vườn chia sáu dải thì cần hai thùng, một cho phía đi lên, một cho phía đi xuống. Thùng nào cũng cao 9 mét.](figs/04-vi.svg)

Nhưng nước thì hay gợn sóng. Bạn hình dung một mép đất cứ lên rồi xuống, gợn sau ngắn hơn và thấp hơn gợn trước, và trong mét cuối cùng trước khi tới cổng có vô số gợn như thế. Giả sử các gợn cao $\frac12$, $\frac13$, $\frac14$ mét và cứ thế. Gợn thứ hai và gợn thứ ba cộng lại đã cao hơn nửa mét, bốn gợn tiếp theo cũng thế, tám gợn sau đó cũng thế, và không bao giờ hết. Thùng dành cho chúng mà chồng lên nhau thì cao hơn mọi ngọn tháp. Những cái thùng như thế không cho ta biết phần còn ngờ có bé hay không, nên ta cần một lý do khác. Lý do này xem từng mẩu một.

![Hình 5. Mép đất có vô số gợn sóng ở gần cổng. Thùng dành cho chúng mà chồng lên nhau thì cao mãi không hết, nhưng càng gần cổng thì gợn càng thấp.](figs/05-vi.svg)

## Mẩu nào cũng thấp

Ta trở lại khu vườn và xem mép vườn dốc đến đâu. Chiều sâu ở hai chỗ $x$ và $y$ chênh nhau

$$\frac{y(60-y)}{100}-\frac{x(60-x)}{100}=(y-x)\cdot\frac{60-x-y}{100}.$$

Ở đây $x+y$ nằm giữa $0$ và $120$, nên phân số ấy nằm giữa $0{,}6$ và $-0{,}6$. Đi một mét đường thì chiều sâu đổi nhiều nhất $60$ xentimét. Vậy trong một dải rộng $w$ mét, vải sâu hơn ván nhiều nhất $0{,}6\,w$ mét.

Giáo sư nói một mét vuông. Alice nghĩ: các dải cộng lại rộng $60$ mét. Nếu mẩu thừa nào cũng thấp hơn $\frac1{60}$ mét thì tất cả cộng lại chưa tới $60\cdot\frac1{60}=1$ mét vuông. Vậy cô chia các dải hẹp hơn $\frac1{36}$ mét, vì $0{,}6\cdot\frac1{36}=\frac1{60}$. Như thế phải có hơn $2160$ dải.

![Hình 6. Các mẩu thừa của khu vườn khi chia mười hai dải. Mẩu nào cũng thấp hơn cái thanh bên phải, nên cộng lại chưa tới chiều cao của thanh nhân với 60 mét.](figs/06-vi.svg)

Với hai cái thùng cao $9$ mét, phần còn ngờ nhiều nhất là $2\cdot9\cdot\frac{60}n=\frac{1080}n$, nên chỉ cần hơn $1080$ dải, vì xếp vào thùng thì tận dụng được chuyện các mẩu chồng khít lên nhau. Cách mới tốn dải gấp đôi, nhưng chẳng cần biết mép đất lên hay xuống. Cách ấy chỉ cần một điều: cho trước chiều cao nào cũng có **một bề rộng dùng chung cho cả cánh đồng**, để không mẩu thừa nào cao hơn thế.

Khi nào thì có một bề rộng như vậy? Mép đất phải liên tục, nghĩa là không có chỗ nhảy: ở từng chỗ một, nếu chỉ đi một quãng ngắn thì chiều sâu đổi ít bao nhiêu cũng được. Nhưng ngắn bao nhiêu thì mỗi chỗ một khác. Chỗ dốc đòi dải hẹp, chỗ thoai thoải thì dải rộng cũng được. Ta cần một bề rộng tốt cho mọi chỗ cùng một lúc. Chương 6 có định lý nói về việc này. Nếu mép đất liên tục tại mọi chỗ của con đường, **kể cả hai đầu**, thì với mỗi chiều cao có một bề rộng dùng được khắp nơi. Đó gọi là liên tục đều. Ở đây ta tin định lý ấy và không chứng minh lại.

![Hình 7. Cùng một chiều cao cho trước, ở chỗ dốc và ở chỗ thoai thoải. Chỗ dốc cần dải hẹp, và dải hẹp ấy ở chỗ thoai thoải cũng dùng được.](figs/07-vi.svg)

Vậy với mép đất liên tục nào ta cũng thắng cược, có gợn sóng hay không. Giáo sư đưa ra độ chênh. Alice lấy độ chênh chia cho chiều dài con đường. Được một chiều cao, định lý cho cô một bề rộng, và cô chia dải theo bề rộng ấy hoặc hẹp hơn một chút. Mẩu nào cũng thấp hơn chiều cao kia, nên cộng lại chưa tới độ chênh của ông.

Còn nếu thiếu mất một đầu thì sao? Chỗ thứ tư trong danh sách là một bãi lầy. Ở chỗ cách cổng $x$ mét, từ đường ra đến mép nước là $\frac1x$ mét: ở mét thứ $1$ là một mét, ở $0{,}1$ là mười mét, ở $0{,}01$ là một trăm mét. Qua khỏi cổng thì chỗ nào mép bãi cũng liên tục. Nhưng ngay tại cổng thì $\frac1x$ không có giá trị, và gần cổng thì không bề rộng nào dùng được. Dải đầu tiên hẹp đến mấy cũng không có chiều sâu lớn nhất, nên chẳng tấm vải nào đủ dài. Bà Rood ghi bên cạnh: "không bán".

::: {.verse}
**Cái thùng của Oliver**

| Vải thừa mỗi dải một phần,
| cậu đem đẩy lại xếp dần vào nhau.
| Mẩu này vừa hết ở đâu
| là nơi mẩu kế bắt đầu nằm lên.
|
| Chia thêm nhiều dải kề bên,
| chiều cao thùng vẫn giữ nguyên, hẹp dần.
| Bậc kia có nhảy mấy lần
| cũng nằm gọn cả, chẳng cần thùng thêm.
|
| Đồi lên rồi xuống êm đềm,
| lên cần một chiếc, xuống thêm một thùng.
| Gợn nhiều vô số, trập trùng,
| thì đo từng mẩu, cao chừng bao nhiêu.
:::

## Con đường đã đi

![Hình 8. Hai lý do độc lập với nhau, có một là đủ. Bên trái xếp mọi mẩu vào một thùng, bên phải đo riêng từng mẩu.](figs/08-vi.svg)

Trang đầu của danh sách đã xong. Vừa lúc ấy ông thợ làm bánh đi tới. Ông không muốn mua cả một cánh đồng, ông chỉ muốn ba mươi mét đầu trong cánh đồng của giáo sư Abel. Theo sau ông là ông chủ cối xay với một tờ giấy. Trong giấy, giáo sư đã hứa cho ông khu vườn bên kia đường, mà giáo sư thì chưa mua khu vườn ấy. Nếu cánh đồng bị cắt ra đem bán thì diện tích các mảnh cộng lại có bằng diện tích cả cánh đồng không? Và mảnh đất còn nợ thì tính thế nào?

## Bí mật toán học

> **Hàm số đơn điệu.** Nếu $f$ không lúc nào giảm trên $[a;b]$, hoặc không lúc nào tăng trên đó, thì $f$ khả tích trên $[a;b]$. Với $n$ đoạn bằng nhau,
>
> $$U(f,P_n)-L(f,P_n)=\frac{(b-a)\,|f(b)-f(a)|}n.$$
>
> **Hàm số liên tục.** Nếu $f$ liên tục trên đoạn $[a;b]$ thì $f$ khả tích trên $[a;b]$.
>
> **Lý do của điều thứ hai.** Cho $\varepsilon>0$. Có một số $\delta>0$ sao cho với mọi $x,y$ thuộc $[a;b]$
>
> $$|x-y|<\delta\quad\text{thì}\quad|f(x)-f(y)|<\frac\varepsilon{b-a}.$$
>
> Khi các đoạn bằng nhau và hẹp hơn $\delta$ thì mọi hiệu $M_k-m_k$ đều nhỏ hơn $\frac\varepsilon{b-a}$, vậy $U(f,P)-L(f,P)<\varepsilon$.

Cách đọc các ký hiệu: $P_n$ là phân hoạch thành $n$ đoạn bằng nhau, $L$ và $U$ là tổng dưới và tổng trên của phân hoạch ấy. $m_k$ và $M_k$ là cận dưới đúng và cận trên đúng của $f$ trên đoạn thứ $k$. $\varepsilon$ là độ chênh cho trước, $\delta$ là bề rộng để trả lời.

Phần thứ hai dựa vào hai định lý của Chương 6, và ở đây ta tin chúng: hàm số liên tục trên một đoạn thì đạt giá trị nhỏ nhất và giá trị lớn nhất trên mỗi đoạn con, và hàm số ấy liên tục đều (định lý Heine và Cantor). Trường hợp đơn điệu không cần đến định lý nào trong hai định lý ấy.

Còn nhiều hàm số khả tích khác nữa. Nếu $f$ bị chặn, chỉ có bước nhảy ở hữu hạn chỗ và liên tục ở những chỗ còn lại, ta cắm một cọc ở mỗi bên của từng bước nhảy, sát nhau đến mức mấy dải ấy hầu như không có diện tích. Ở phần còn lại thì $f$ liên tục. Vậy $f$ khả tích.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm số đơn điệu thì khả tích | Mọi mẩu thừa trong một thùng | Thắng cược mà không cần công thức |
| Bước nhảy có thể vô hại | Cầu thang không có bậc đầu tiên | Gặp bước nhảy không phải sợ |
| Đổi chiều hữu hạn lần | Mỗi lần lên hay xuống một thùng | Phần lớn các đường cong ta gặp |
| Hàm số liên tục thì khả tích | Mẩu nào cũng thấp hơn một thanh | Đường cong có bao nhiêu gợn sóng cũng được |
| Đoạn có cả hai đầu | Bãi lầy không có chiều sâu lớn nhất ở cổng | Biết định lý dừng ở đâu |

## Thử nghĩ xem

1. Chiều sâu là $\sqrt x$ với $x$ từ $0$ đến $4$. Bao nhiêu dải bằng nhau thì phần còn ngờ bé hơn một phần nghìn?
2. Một mép đất tăng, giảm rồi lại tăng, mỗi lần $5$ mét. Các thùng chồng lên nhau cao bao nhiêu, và với các dải rộng $w$ thì phần còn ngờ nhiều nhất là bao nhiêu?
3. Bãi lầy $\frac1x$ được cắt bỏ đoạn đầu và chỉ bán từ $0{,}01$ đến $1$. Bây giờ có thắng cược không?

::: {.answers}
**Lời giải.** 1. Chiều sâu tăng từ $0$ đến $2$, nên thùng có diện tích $2\cdot\frac4n=\frac8n$. Số này bé hơn $\frac1{1000}$ khi có hơn $8000$ dải. 2. Ba thùng cao $5$ mét thì được $15$ mét, và phần còn ngờ nhiều nhất là $15\,w$. Nếu một dải chứa chỗ đổi chiều thì mẩu thừa ở đó nằm vừa một trong các khe mà dải ấy còn trống trong các thùng, nên không cao hơn tổng hai phần nó chiếm trong hai thùng. 3. Có, và có đến hai lý do. Từ $0{,}01$ đến $1$ chiều sâu chỉ giảm, từ $100$ mét xuống $1$ mét. Và ở đó chiều sâu liên tục, kể cả tại hai đầu.
:::

## Ghi chú lịch sử

**Cái thùng của Newton.** Trong quyển thứ nhất của bộ *Principia*, Isaac Newton vẽ một đường cong với những hình bình hành ở trong và ở ngoài, đáy bằng nhau. Trong Bổ đề II, ông cộng mọi phần chênh lệch giữa hình trong và hình ngoài, và được đúng một hình chữ nhật. Hình ấy rộng bằng một đáy và cao bằng tổng mọi chiều cao. Ông viết rằng khi bề rộng thu nhỏ mãi, hình chữ nhật này bé hơn mọi khoảng cho trước. Vì vậy cuối cùng hình ở trong, hình ở ngoài và hình cong nằm giữa trở thành bằng nhau. Trong Bổ đề III ông cho các đáy rộng hẹp khác nhau, và lấy đáy rộng nhất làm bề rộng của hình chữ nhật.

*Nguồn: I. Newton, "The Mathematical Principles of Natural Philosophy", bản dịch tiếng Anh của A. Motte, New York 1846, quyển I, phần I, trên Wikisource.*
