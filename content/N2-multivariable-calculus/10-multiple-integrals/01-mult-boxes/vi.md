---
title: Hộp dưới, hộp trên
form: 2
quote: "Lúc nào cũng nhét thêm được một cái hộp, người không phải khiêng bảo thế."
by: "Oliver, đứng thở giữa bậc thềm kho tuyết"
---

Oliver viết một tờ hóa đơn. Đó là tờ hóa đơn đầu tiên trong đời cậu, và trên đó ghi: *Tiền tuyết, 39 ly sữa.* Ông bán sữa cũng viết một tờ, tờ của ông ghi: *Cũng chỗ tuyết ấy, 14 ly.* Hai người đều đã đếm lại hai lần, và không ai đếm nhầm.

Kho tuyết là một ngôi nhà đá khoét vào sườn núi phía râm, cao hơn ga cáp treo cuối cùng một quãng. Mùa đông và mùa xuân, người dưới thung lũng xúc tuyết đổ vào các phòng. Sang hè, tuyết giữ cho sữa khỏi chua. Ông bán sữa của kho tuyết mua tuyết và trả bằng sữa, cứ mười lít tuyết một ly. Ông đeo một cái cốc bên thắt lưng, nuôi một con mèo xám ngoài bậc cửa, và hễ nghe ai nói "khoảng chừng" là ông đau bụng.

Oliver đã đổ tuyết vào căn phòng nhỏ nhất, dài một mét, rộng một mét. Cậu hất tuyết qua một ô cửa ở góc đông bắc. Ở góc ấy tuyết dày một mét, còn dọc hai bức tường bên kia thì chẳng có lấy một bông. Cô bé Alice cầm que đo đi một vòng và tìm ra quy luật. Gọi $x$ là số mét đi thẳng về đông, $y$ là số mét đi thẳng về bắc, tính từ góc trống ở phía tây nam. Tại chỗ $(x;\ y)$, tuyết dày $xy$ mét.

![Hình 1. Tuyết trong căn phòng nhỏ và bản đồ phẳng của sàn phòng. Tại điểm A, tức là (0,5; 0,5), tuyết dày 0,25 mét. Mỗi đường cong trên bản đồ nối những chỗ tuyết dày bằng nhau.](figs/01-vi.svg)

## Nắp phẳng đậy lên đống tuyết cong

Hộp thì dễ. Thể tích của hộp là dài nhân rộng nhân cao. Cắt một cái hộp ra, các mảnh gộp lại vẫn có thể tích bằng cả hộp. Chẳng hạn chia mỗi cạnh $1$ mét thành bốn phần tư, thì $1\times1$ thành $(\frac14+\frac14+\frac14+\frac14)\times(\frac14+\frac14+\frac14+\frac14)$. Nhân hai ngoặc ra, ta được $16$ tích nhỏ, mỗi ô sàn một tích, cộng lại đúng bằng $1$.

Nhưng mặt trên của đống tuyết này lại cong, như tấm khăn trải bàn bị ai nhấc lên một góc. Alice đã nghĩ đến chuyện xấu nhất. Hộp nào cũng có nắp phẳng, nên dùng cả nghìn cái hộp cũng chẳng đong được thật đúng chỗ tuyết này.

Hai tờ hóa đơn ra đời như thế này. Hai người kẻ cùng một tấm lưới trên sàn, bốn dải theo hướng đông, bốn dải theo hướng bắc, được $16$ ô, mỗi ô rộng $\frac1{16}$ mét vuông. Ở mỗi ô, ông bán sữa ấn vào trong tuyết một cái hộp cao bằng chỗ tuyết *thấp nhất* của ô, để không hộp nào thò ra ngoài. "Chừng này thì chắc chắn tôi đã nhận," ông nói. Cũng ở mỗi ô, Oliver chụp lên tuyết một cái hộp cao bằng chỗ tuyết *cao nhất* của ô, để không bông tuyết nào ló ra. "Chừng này thì chắc chắn cháu đã khiêng," cậu nói. Nói vậy cũng đúng, nếu tính cả không khí.

![Hình 2. Bên trái: hộp của ông bán sữa nằm lọt trong tuyết. Bên phải: hộp của Oliver trùm kín tuyết. Cả hai dùng cùng 16 ô sàn.](figs/02-vi.svg)

Trong mỗi ô, tuyết thấp nhất ở góc tây nam và cao nhất ở góc đông bắc, vì $xy$ tăng theo cả hai hướng. Bảng dưới đây là bản đồ của sàn phòng, hướng bắc ở trên. Mỗi ô ghi bề dày thấp nhất và bề dày cao nhất, đơn vị là $\frac1{16}$ mét.

| $y$ | $x$ từ $0$ đến $\frac14$ | $\frac14$ đến $\frac12$ | $\frac12$ đến $\frac34$ | $\frac34$ đến $1$ |
|---|---:|---:|---:|---:|
| $\frac34$ đến $1$ | 0 và 4 | 3 và 8 | 6 và 12 | 9 và 16 |
| $\frac12$ đến $\frac34$ | 0 và 3 | 2 và 6 | 4 và 9 | 6 và 12 |
| $\frac14$ đến $\frac12$ | 0 và 2 | 1 và 4 | 2 và 6 | 3 và 8 |
| $0$ đến $\frac14$ | 0 và 1 | 0 và 2 | 0 và 3 | 0 và 4 |

Cộng các số đứng trước, ta được $36$. Cộng các số đứng sau, ta được $100$. Mỗi số là một chiều cao có đơn vị $\frac1{16}$ mét, dựng trên một ô rộng $\frac1{16}$ mét vuông:

$$L=\frac{36}{16}\cdot\frac1{16}=\frac9{64},\qquad U=\frac{100}{16}\cdot\frac1{16}=\frac{25}{64}$$

Số $L$ gọi là **tổng dưới**, số $U$ gọi là **tổng trên**. Muốn có tổng dưới, ta lấy chiều cao thấp nhất của mỗi ô nhân với diện tích ô ấy, rồi cộng tất cả các ô. Muốn có tổng trên, ta cũng làm vậy với chiều cao cao nhất. Một mét khối là $1000$ lít, nên hộp của ông bán sữa chứa $140{,}625$ lít, hộp của Oliver chứa $390{,}625$ lít. Cứ mười lít một ly, một bên được $14$ ly đầy, bên kia được $39$.

Thể tích thật của đống tuyết nằm giữa hai số này.

## Con mèo mất chỗ nằm

Giữa nắp hộp dưới và nắp hộp trên có một chỗ trống, và con mèo đã dọn vào đó. Với tấm lưới này, chỗ trống rộng $\frac{25}{64}-\frac9{64}=\frac14$ mét khối, tức là $250$ lít. Đối với một con mèo, đó là cả một phòng khiêu vũ.

Rồi Alice chia đôi mọi dải. Hãy nhìn riêng một ô, từ $\frac12$ đến $\frac34$ theo cả hai hướng. Ta đo chiều cao theo đơn vị $\frac1{64}$ mét. Nắp hộp dưới của ô ấy trước đây ở mức $16$. Bây giờ ở đó có bốn hộp nhỏ, và mỗi hộp được nâng lên tới chỗ tuyết thấp nhất trong phần của mình, tức là $16$, $20$, $20$ và $25$. Không hộp nào tụt xuống, vì chỗ thấp nhất của một phần không thể thấp hơn chỗ thấp nhất của cả ô. Nắp hộp trên trước đây ở mức $36$, và cũng vì lẽ ấy, bốn phần của nắp hạ xuống $25$, $30$, $30$ và $36$.

![Hình 3. Một ô trước và sau khi cắt, nhìn từ phía đông nam. Nắp dưới chỉ có thể nâng lên, nắp trên chỉ có thể hạ xuống. Đơn vị chiều cao là 1/64 mét.](figs/03-vi.svg)

Một tấm lưới gọi là **mịn hơn** tấm lưới khác nếu giữ lại mọi đường kẻ cũ và có thêm những đường mới. Khi ấy mỗi ô cũ bị cắt thành nhiều phần, và ô nào cũng lý luận được như trên. Vậy lưới mịn hơn không bao giờ làm tổng dưới nhỏ đi, cũng không bao giờ làm tổng trên lớn lên.

Alice tính cả hai tổng cho vài tấm lưới. Từ $1$ dải sang $2$, $4$ rồi $8$ dải, lưới sau đều mịn hơn lưới trước. Lưới $100$ dải thì không giữ các đường kẻ của lưới $8$ dải, nhưng vẫn tính được hai tổng như thường. Với $n$ dải theo mỗi hướng, các chiều cao thấp nhất xếp thành một bảng cửu chương nhỏ, và tổng của cả bảng là $(0+1+\dots+(n-1))^2$. Nhờ vậy ta có hai công thức ở hàng cuối.

| Số dải theo mỗi hướng | Tổng dưới | Tổng trên | Chỗ cho mèo |
|---|---:|---:|---:|
| 1 | 0 | 1 | 1000 lít |
| 2 | 0,0625 | 0,5625 | 500 lít |
| 4 | 0,1406 | 0,3906 | 250 lít |
| 8 | 0,1914 | 0,3164 | 125 lít |
| 100 | 0,245025 | 0,255025 | 10 lít |
| $n$ | $\left(\dfrac{n-1}{2n}\right)^2$ | $\left(\dfrac{n+1}{2n}\right)^2$ | $\dfrac1n$ mét khối |

Cột cuối là hiệu của hai tổng, tức là khe hở giữa chúng. Ở hàng cuối, hiệu ấy bằng $\frac{(n+1)^2-(n-1)^2}{4n^2}=\frac{4n}{4n^2}=\frac1n$. Với $100$ dải, tất cả chỗ trống dưới tất cả các nắp gộp lại chỉ còn mười lít. Con mèo choán hết bốn lít, bèn đứng dậy, nhìn tấm lưới một hồi lâu.

::: {.verse}
**Con mèo giữa hai nắp**

| Mèo nằm giữa hai nắp,
| Rộng tựa cả gian nhà,
| Vươn vai rồi lăn lộn,
| Mơ đuổi chuột thật xa.
|
| Lưới cắt thêm một lượt,
| Nắp dưới nhích lên dần,
| Nắp trên thì hạ xuống,
| Mèo đành phải co chân.
|
| Lại cắt thêm lượt nữa,
| Mèo đứng dậy, bỏ đi:
| "Giữa hai nắp chỉ chứa
| Đúng tuyết, chẳng thừa gì."
:::

## Con số duy nhất còn ở lại

Số nào được ở lại? Đó phải là một số không nhỏ hơn tổng dưới nào và không lớn hơn tổng trên nào. Nhìn hai công thức: $\frac{n-1}{2n}$ luôn nhỏ hơn $\frac12$, còn $\frac{n+1}{2n}$ luôn lớn hơn $\frac12$. Vậy với mọi $n$, số $\frac14$ nằm giữa hai bình phương. Ngoài ra không còn số thứ hai nào. Giả sử có một số nữa cách $\frac14$ một lít, thì cả hai số phải cùng lọt vào mọi khe hở. Nhưng với $2000$ dải, cả khe hở chỉ còn nửa lít. Nếu hai số cách nhau ít hơn nữa, ta lấy nhiều dải hơn nữa.

![Hình 4. Các tổng dưới tiến từ bên trái, các tổng trên tiến từ bên phải. Chỉ có số 1/4 nằm giữa chúng với mọi tấm lưới.](figs/04-vi.svg)

Nhưng ông bán sữa vẫn còn một điều nghi ngại. Ông và Oliver đã dùng chung một tấm lưới. Nếu mỗi người kẻ một lưới riêng thì sao? Có khi nào tổng dưới của lưới này lại lớn hơn tổng trên của lưới kia không? Alice trải cả hai tấm lưới lên cùng một sàn và giữ lại mọi đường kẻ. Tấm lưới chung ấy có đủ đường kẻ của cả hai, tức là mịn hơn từng tấm một. Cho nên từ lưới riêng sang lưới chung, tổng dưới của ông bán sữa chỉ có thể tăng, tổng trên của Oliver chỉ có thể giảm. Còn trên chính lưới chung thì nắp dưới nào cũng ở dưới nắp trên của mình. Vì thế:

$$0{,}1406\le0{,}162\le0{,}357\le0{,}4444$$

Ngoài cùng bên trái là lưới $4$ nhân $4$ ô của ông bán sữa, ngoài cùng bên phải là một tấm lưới $3$ nhân $3$ ô của Oliver, ở giữa là hai tổng trên lưới chung, đã làm tròn. Trong lý lẽ này, ta không hề dùng đến chuyện chiều cao là $xy$. Với mọi đống tuyết có giới hạn về chiều cao, và với mọi tấm lưới, tổng dưới nào cũng không vượt quá tổng trên nào.

![Hình 5. Lưới của ông bán sữa, lưới của Oliver, và lưới chung có mọi đường kẻ của cả hai.](figs/05-vi.svg)

Bây giờ ta nói được thể tích dưới một mặt cong nghĩa là gì. Nếu có đúng một số nằm giữa mọi tổng dưới và mọi tổng trên, số ấy gọi là **tích phân** của chiều cao $f$ trên sàn $Q$, và ta nói $f$ **khả tích** trên $Q$. Sàn có hai hướng nên ta viết hai dấu tích phân, và gọi là **tích phân kép**:

$$\iint_Q xy\,dA=\frac14$$

Ký hiệu $dA$ nhắc tới những diện tích nhỏ đã nhân với chiều cao. Ở N1, tập về hàm một biến, ta kẹp một diện tích cong giữa những tấm ván mỏng ở dưới và ở trên. Giờ thì ván đã thành hộp.

Muốn biết tích phân có tồn tại hay không, chẳng cần biết trước giá trị. Chỉ cần đuổi được con mèo đi: với mỗi lượng nhỏ, nhỏ đến đâu cũng được, có một tấm lưới mà tổng trên và tổng dưới chênh nhau ít hơn lượng ấy. Đó là **tiêu chuẩn Riemann**. Chiều ngược lại cũng đúng. Nếu chỉ có một số nằm giữa, thì có những tổng dưới gần số ấy bao nhiêu tùy ý, có những tổng trên cũng vậy, và lưới chung làm cho cả hai cùng gần một lúc.

Nãy giờ ta đã ngầm dùng một điều kiện. Ở mỗi ô, tuyết phải có chỗ cao nhất và chỗ thấp nhất, hay ít ra cũng có một mức không chỗ nào vượt qua. Nếu trong một ô tuyết cứ cao mãi không có giới hạn, thì không có hộp trên nào trùm nổi ô ấy, và Oliver không biết bắt đầu đếm từ đâu. Vậy các tổng này chỉ dành cho chiều cao **bị chặn**. Những chiều cao không bị chặn sẽ được nói tới ở Truyện 10.8.

## Mỗi ô một que đo

Ông bán sữa không muốn cả đời còn lại cứ phải đi dò chỗ thấp nhất của từng ô. Liệu cắm một que đo vào chỗ nào tùy ý trong mỗi ô, rồi nhân bề dày ở đó với diện tích ô, có được không? Bề dày ở chỗ nào cũng không kém chỗ thấp nhất và không hơn chỗ cao nhất của ô. Cho nên, dù cắm que ở đâu, tổng các tích ấy, gọi là **tổng Riemann**, cũng nằm giữa $L$ và $U$. Với lưới $100$ dải, mọi tổng như vậy đều sai không quá mười lít.

Alice thử ngay với tấm lưới thưa $16$ ô và cắm que vào chính giữa mỗi ô. Lấy đơn vị $\frac1{64}$ mét, hàng ô phía nam có bề dày $1$, $3$, $5$ và $7$, còn cả bốn hàng cộng lại là $16+48+80+112=256$, tức là $4$ mét. Nhân với $\frac1{16}$, ta được $\frac14$, đúng bằng thể tích. May đến thế thì hiếm, và ta sẽ trở lại chuyện này ở Truyện 10.7.

![Hình 6. Mỗi ô trong 16 ô có một que đo cắm ở giữa. Bản đồ ghi bề dày mà các que đo được, đơn vị là 1/64 mét. Cộng lại được 256.](figs/06-vi.svg)

Người ta đo nước trong một hồ chứa cũng bằng cách này. Chẳng ai nhấc cái hồ ra khỏi chỗ. Người ta chèo thuyền theo một tấm lưới, thả quả dọi ở mỗi chỗ hai đường cắt nhau, rồi cộng các tích độ sâu nhân diện tích.

Cũng không có gì bắt ta dừng lại ở hai hướng. Hãy cắt một cái thùng thành những hộc nhỏ theo hướng đông, hướng bắc và hướng lên trên. Tuyết dưới đáy thùng bị nén chặt nên mật độ cao hơn, tức là mỗi lít nặng nhiều kilôgam hơn. Trong mỗi hộc, ta lấy mật độ nhỏ nhất và mật độ lớn nhất, nhân với thể tích của hộc rồi cộng lại. Nằm giữa mọi tổng ấy là khối lượng của tuyết trong thùng. Đó là một **tích phân bội ba**, viết với ba dấu là $\iiint f\,dV$. Bây giờ hàm $f$ là mật độ, không còn là chiều cao nữa, nhưng cách cộng vẫn y nguyên. Tích phân kép, tích phân bội ba và những tích phân nhiều hướng hơn nữa gọi chung là **tích phân bội**.

## Con đường đã đi

![Hình 7. Con đường từ sàn phòng đến tích phân.](figs/07-vi.svg)

Một phần tư mét khối là $250$ lít, vậy Oliver được $25$ ly sữa. Cậu uống hai ly ngay tại chỗ, đổ hai mươi ba ly còn lại vào bình mang về, và viết vào sổ của ông bán sữa:

::: {.verse}
**Viết vào sổ ông bán sữa**

| Hộp nằm trong tuyết: còn vơi,
| Hộp trùm lên tuyết: thêm hơi gió trời.
| Lưới càng cắt nhỏ từng nơi,
| Nắp trên nắp dưới chẳng rời nhau xa.
| Lưới ông hay lưới của ta
| Cùng ôm một số, thật thà, không hai.
| Tuyết là số ấy, không sai,
| Bán mua cứ thế, chẳng ai thiệt gì.
:::

Nhưng ông bán sữa vẫn chưa vui hẳn. Đống tuyết này hiền quá. Chỗ thấp nhất và chỗ cao nhất của mỗi ô đều nằm ngay ở góc, và chưa kịp hỏi thì khe hở đã là $\frac1n$. Ông nhìn sang cánh cửa bên cạnh, cánh cửa sơn xanh, phía sau còn chưa ai đo đạc gì. Trước khi mở cửa, Alice có dám hứa với ông rằng cũng có một tấm lưới đủ tốt cho đống tuyết trong ấy không?

## Bí mật toán học

> Cho $Q$ là một hình hộp trong mặt phẳng, tức là một hình chữ nhật $Q=[a;b]\times[c;d]$, gồm mọi điểm $(x;\ y)$ với $a\le x\le b$ và $c\le y\le d$. Diện tích của $Q$ là $v(Q)=(b-a)(d-c)$. Cho $f$ là một hàm **bị chặn** trên $Q$: mọi giá trị của $f$ nằm giữa hai số cố định.
>
> **Lưới** (phép phân hoạch)**:** một lưới $P$ chia mỗi cạnh của $Q$ thành hữu hạn đoạn, và nhờ đó chia $Q$ thành các ô $R$. Các diện tích $v(R)$ cộng lại bằng $v(Q)$.
>
> **Tổng dưới và tổng trên** (tổng Darboux)**:** gọi $m_R$ là số lớn nhất sao cho $m_R\le f(x,y)$ ở mọi chỗ trên $R$, và $M_R$ là số nhỏ nhất sao cho $f(x,y)\le M_R$ ở mọi chỗ trên $R$. Khi đó
>
> $$L(f,P)=\sum_R m_R\,v(R),\qquad U(f,P)=\sum_R M_R\,v(R)$$
>
> **Hai lưới:** $L(f,P)\le U(f,P')$ với mọi lưới $P$ và $P'$ của $Q$.
>
> **Tích phân:** nếu có đúng một số $I$ thỏa mãn $L(f,P)\le I\le U(f,P)$ với mọi lưới $P$, thì $f$ **khả tích** trên $Q$, và $\displaystyle\iint_Q f\,dA=I$.
>
> **Tiêu chuẩn Riemann:** $f$ khả tích khi và chỉ khi với mỗi $\varepsilon>0$ có một lưới $P$ sao cho $U(f,P)-L(f,P)<\varepsilon$.

Cách đọc các ký hiệu: $[a;b]$ là đoạn thẳng từ $a$ đến $b$, kể cả hai đầu. Dấu $\times$ giữa hai đoạn như thế tạo thành một hình chữ nhật. Dấu $\sum_R$ nghĩa là "cộng trên mọi ô $R$". Chữ Hy Lạp $\varepsilon$, đọc là epsilon, là một lượng nhỏ do người khác tùy ý chọn. Nếu trên $R$ có chỗ tuyết thấp nhất và chỗ tuyết cao nhất, thì $m_R$ và $M_R$ là bề dày ở hai chỗ đó. Sách thường gọi hai số này là cận dưới đúng (infimum) và cận trên đúng (supremum) của $f$ trên $R$. Với ba hướng, mỗi ô là một hộc nhỏ, $v(R)$ là thể tích của hộc, và tích phân viết là $\iiint_Q f\,dV$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng dưới | Hộp của ông bán sữa nằm lọt trong tuyết | Có một số chắc chắn không vượt quá thể tích |
| Tổng trên | Hộp của Oliver trùm kín tuyết | Có một số chắc chắn không kém thể tích |
| Lưới mịn hơn: giữ đường cũ, thêm đường mới | Nắp dưới nâng lên, nắp trên hạ xuống | Đưa hai số lại gần nhau |
| Lưới chung | Mọi đường kẻ của hai lưới trên một sàn | So sánh các tổng của hai lưới khác nhau |
| Tích phân | Con số duy nhất còn ở lại giữa các nắp | Nói rõ thể tích là gì |
| Tiêu chuẩn Riemann | Con mèo bị đuổi đi | Biết thể tích tồn tại trước khi biết giá trị |
| Tổng Riemann | Mỗi ô một que đo | Đo nhanh, mà vẫn ở giữa $L$ và $U$ |

## Thử nghĩ xem

1. Một căn phòng $1$ nhân $1$ mét chứa tuyết dày $0{,}3$ mét ở mọi chỗ. Với lưới chỉ có một ô thì $L$ và $U$ bằng bao nhiêu? Tích phân bằng bao nhiêu?
2. Ông bán sữa dùng một triệu ô, Oliver chỉ dùng một ô. Vì sao tổng của ông bán sữa vẫn không thể lớn hơn tổng của Oliver?
3. Trong căn phòng nhỏ, tuyết dày $xy$ mét. Ông bán sữa chỉ chia theo hướng đông, thành $n$ dải, mỗi dải chạy suốt phòng từ nam lên bắc. Khi $n$ lớn dần, khe hở có tiến về $0$ không?

::: {.answers}
**Lời giải.** 1. Bề dày thấp nhất và cao nhất đều là $0{,}3$, nên $L=U=0{,}3\times1=0{,}3$. Giữa hai số ấy chỉ có một số, và tích phân bằng $0{,}3$ mét khối. 2. Hãy trải cả hai lưới lên một sàn. Sang lưới chung, tổng của ông bán sữa chỉ có thể tăng, tổng của Oliver chỉ có thể giảm, mà ở đó nắp dưới vẫn nằm dưới nắp trên. 3. Không. Trong mỗi dải, bề dày thấp nhất là $0$, ở sát tường nam, nên $L=0$ với mọi $n$. Bề dày cao nhất của mỗi dải nằm ở tường bắc, nên $U$ luôn lớn hơn diện tích dưới đoạn thẳng có chiều cao $x$, tức là lớn hơn $\frac12$. Phải chia theo cả hai hướng mới được.
:::

## Ghi chú lịch sử

**Kepler và cây que đo.** Tháng 11 năm 1613, nhà thiên văn Johannes Kepler cho xếp mấy thùng rượu vang vào nhà mình ở Linz. Bốn ngày sau, người bán mang một cây que đo đến. Ông ta đút que chéo qua lỗ rót xuống tận đáy từng thùng rồi đọc ngay số lượng trên que, không để ý hình dáng của thùng, cũng không tính toán gì. Kepler tự hỏi: với những hình cong khác nhau như thế, một con số có đủ không? Ông viết hẳn một cuốn sách về chuyện này, in năm 1615, trong đó các khối cong được ghép từ rất nhiều mảnh mỏng. Ông thấy rằng với thùng của người Áo, nhờ tỉ lệ của chúng, cây que ấy dùng được.

*Nguồn: J. Kepler, lời đề tặng của Nova stereometria doliorum vinariorum, Linz 1615, theo bản dịch tại artwaste.land, "Kepler's Wine Barrel".*

**Hai cái tổng.** Hai tổng kẹp tích phân từ dưới và từ trên mang tên Gaston Darboux. Năm 1875, ông công bố cách nhìn của mình về tích phân Riemann. Ông định nghĩa tổng trên và tổng dưới, rồi gọi một hàm là khả tích nếu hiệu của hai tổng tiến về 0 khi lưới mịn dần. Như vậy ông cũng hỏi đúng điều mà hai tờ hóa đơn trong truyện này hỏi: khe hở giữa chúng có mất đi không?

*Nguồn: MacTutor History of Mathematics, "Jean Gaston Darboux".*
