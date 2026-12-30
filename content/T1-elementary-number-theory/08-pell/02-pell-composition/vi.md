---
title: Hai thửa ruộng sinh ra thửa thứ ba
form: 2
quote: "Sáng nay tôi làm lễ cưới cho hai thửa ruộng, và không bên nào đến muộn."
by: "Nhật ký của bà công chứng viên, ở mục Thời tiết"
---

Đêm qua có ai đó đã làm tính trên cánh cửa nhà kho. Đó là người cháu thứ hai. Anh không ngủ được nên để lại ba dòng phấn. Dòng thứ nhất nói về hai thửa ruộng, ghi $(3;\ 2)$ và $(17;\ 12)$. Dòng thứ hai nói về tám mươi ba thửa, ghi $(9;\ 1)$, bên cạnh là chữ "suýt". Dòng thứ ba nói về sáu mươi mốt thửa, nhưng ở đó không còn đọc được gì, vì viết rồi xóa nhiều đến nỗi mặt gỗ đã bóng lên.

Alice đặt ngón tay lên dòng thứ nhất. Một cặp $(x;\ y)$ là đáp số cho hai thửa ruộng nếu $x^2-2y^2=1$, nghĩa là hình vuông lớn hơn hai hình vuông nhỏ gộp lại đúng một mét vuông. Cặp $(3;\ 2)$ cô phải tìm cả buổi sáng. Còn cặp $(17;\ 12)$ thì chẳng ai gọi cũng đến. Trông chúng giống hệt hai mẹ con.

Đáp số mà cũng có con được ư? Nếu được, chỉ cần một cặp tốt cho số sáu mươi mốt là sẽ có bao nhiêu cặp tùy thích.

## Đám cưới trên đồi

Oliver bảo muốn hai đáp số có con thì trước hết phải cộng chúng lại. Bà công chứng viên đồng ý là phải có đám cưới, nhưng bà không cho làm qua loa. Bà giương ô, lên dây đồng hồ báo thức, rồi hỏi mỗi thửa ruộng hai lần xem có bằng lòng không.

Họ cộng cạnh với cạnh. Đứa con là $(3+17;\ 2+12)=(20;\ 14)$. Rồi họ làm lại, lần này nhân cạnh với cạnh. Chẳng đứa nào giống bố mẹ:

| Cách sinh con | Con của $(3;\ 2)$ và $(17;\ 12)$ | Độ lệch $x^2-2y^2$ |
|---|---:|---:|
| Cộng | $(20;\ 14)$ | $400-392=8$ |
| Nhân | $(51;\ 24)$ | $2601-1152=1449$ |

Số ở cột cuối là **độ lệch** của cặp. Đáng lẽ nó phải bằng $1$, thế mà lần đầu là $8$, lần sau thì hết chịu nổi. Bà công chứng viên gạch tên cả hai đứa khỏi sổ.

Giáo sư Abel lên đồi để hỏi xem có ai cần mấy quả lê ở tận ngọn cây không. Ông nhìn cánh cửa một lúc, rồi hỏi: làm sao nói một cặp số chỉ bằng một số?

Có một số như vậy. Lúc tách độ lệch thành hai dấu ngoặc, ta đã có $x^2-2y^2=(x-y\sqrt2)(x+y\sqrt2)$. Thế là đứng sau cặp $(3;\ 2)$ có số $3+2\sqrt2$. Trên một nền nhà lát gạch vuông cạnh một mét, số ấy là cả một quãng đường: ba bước dọc theo cạnh gạch và hai bước theo đường chéo, vì đường chéo của viên gạch dài $\sqrt2$. Mà hai số thì nhân được với nhau, chẳng ai phải nghĩ ra quy tắc mới.

Trước tiên hãy cho $(3;\ 2)$ cưới chính nó. Ta cần diện tích của hình vuông có cạnh $3+2\sqrt2$.

![Hình 1. Hình vuông cạnh 3 + 2√2 chia thành bốn phần. Ở phần màu cam, hai căn gặp nhau và căn biến mất: 2√2 nhân 2√2 bằng 8.](figs/01-vi.svg)

Bốn phần là $9$, $6\sqrt2$, $6\sqrt2$ và $8$. Hãy nhìn phần cuối. Ở đó $\sqrt2$ gặp $\sqrt2$, thành $2$, nên diện tích lại là một số nguyên. Giờ gom số nguyên với số nguyên, căn với căn:

$$(3+2\sqrt2)^2=(9+8)+(6+6)\sqrt2=17+12\sqrt2$$

Đây rồi. Con của $(3;\ 2)$ là $(17;\ 12)$.

Với mọi $d$ không phải số chính phương và với hai cặp bất kỳ, ta cũng làm như thế. Cứ nhân ra, chỗ nào $\sqrt d$ gặp $\sqrt d$ thì viết $d$:

$$(x+y\sqrt d)(u+v\sqrt d)=(xu+d\,yv)+(xv+yu)\sqrt d$$

Cạnh lớn mới bằng dài nhân dài, cộng với $d$ lần ngắn nhân ngắn. Cạnh nhỏ mới là tổng của hai tích nhân chéo. Cách tạo ra cặp mới này gọi là **phép hợp thành**. Với $(3;\ 2)$ và $(17;\ 12)$, nó cho $(51+48;\ 36+34)=(99;\ 70)$, và quả nhiên $9801=9800+1$.

Có một điều bà công chứng viên không cho phép. Một cặp của hai thửa ruộng không cưới được một cặp của ba thửa ruộng. Nếu $\sqrt2$ gặp $\sqrt3$ thì thành $\sqrt6$, vì bình phương của tích ấy là $2\cdot3$. Mà $\sqrt6$ thì nhà nào cũng không có chỗ chứa.

::: {.verse}
**Đám cưới hai thửa ruộng**

| Bà cầm ô đứng giữa,
| Đọc lời thề hai lần.
| Chú rể còn dính cỏ,
| Cô dâu bùn lấm chân.
|
| "Dài nhân dài, ghi lấy.
| Ngắn nhân ngắn, gấp đôi.
| Cộng vào thành cạnh lớn,
| Thế là nửa việc rồi.
|
| Giờ thì đem nhân chéo,
| Cộng lại được cạnh con."
| Đứa bé vừa ra đó
| Thừa một viên, vuông tròn.
:::

## Hỏi chiếc gương

Đã có hai đứa con ngoan, nhưng thế chưa đủ để tin rằng đứa sau cũng ngoan. Vì sao con của hai đáp số nhất định là một đáp số?

Mỗi số $x+y\sqrt d$ có một bạn đi kèm, chỉ khác ở dấu đứng giữa: $x-y\sqrt d$. Bạn ấy gọi là **số liên hợp** của nó, và ta có thể coi đó là hình của nó trong gương. Một số nhân với hình trong gương của mình thì được $x^2-d\,y^2$, chính là độ lệch. Khi nói về số $x+y\sqrt d$, người ta gọi độ lệch là **chuẩn** của nó.

Giờ hãy xem gương làm gì với một phép nhân. Oliver tin chắc gương sẽ làm hỏng hết, và cậu tính $(3-2\sqrt2)^2$ để cho mọi người thấy. Ở phần có hai căn, trừ nhân trừ thành cộng, nên số $8$ vẫn là $8$. Hai phần nhân chéo thì mỗi phần mang một dấu trừ. Kết quả là $17-12\sqrt2$, đúng là hình trong gương của $17+12\sqrt2$. Nhân trước rồi soi gương, hay soi gương trước rồi nhân, cũng đến cùng một chỗ. Và trong phép tính ấy, số $3$ và số $2$ chẳng có gì đặc biệt.

![Hình 2. Hai đường đi từ góc trên bên trái xuống góc dưới bên phải. Cả hai đều đến cùng một số.](figs/02-vi.svg)

Lý do chỉ có thế. Gọi hai số là $A$ và $B$, hình trong gương của chúng là $A'$ và $B'$. Độ lệch của đứa con là

$$(AB)(A'B')=(AA')(BB')$$

tức là độ lệch của $A$ nhân với độ lệch của $B$. **Độ lệch thì nhân với nhau.** Nếu bố và mẹ đều có độ lệch $1$ thì con có độ lệch $1\cdot1=1$.

## Một bậc lên, một bậc xuống

Thế là một đáp số cũng là cả một cầu thang. Bắt đầu từ cặp tầm thường $(1;\ 0)$, đứng thay cho số $1$, rồi cứ nhân mãi với $3+2\sqrt2$. Mỗi bậc đưa tới một cặp lớn hơn, và không có bậc cuối cùng.

![Hình 3. Mũi tên xanh là nhân với 3 + 2√2. Mũi tên cam là nhân với hình trong gương của nó, tức là lùi lại một bậc.](figs/03-vi.svg)

Oliver tưởng cầu thang ấy chỉ có lên. Nhưng $3+2\sqrt2$ nhân với hình trong gương của nó thì bằng $1$. Vì vậy, phép nhân với $3-2\sqrt2$ gỡ đi đúng những gì phép nhân với $3+2\sqrt2$ đã làm. Từ $(17;\ 12)$ nó đưa xuống $(3;\ 2)$, từ đó xuống $(1;\ 0)$, rồi xuống thêm một bậc nữa, tới $(3;\ -2)$, một thửa ruộng có cạnh mà chưa người đo đất nào từng gặp.

Hai đáp số nhân với nhau lại được một đáp số. Có một đáp số, $(1;\ 0)$, không làm thay đổi gì. Đáp số nào cũng có một bạn đưa ta về chỗ cũ. Một tập hợp như thế gọi là **nhóm**. Các số dư khi chia cho $5$ cũng là một nhóm, nếu ta cộng chúng: $0$ không làm thay đổi gì, còn $3$ đưa $2$ về chỗ cũ. Với các cặp của ta, muốn quay về được thì độ lệch phải bằng $1$. Nếu độ lệch bằng $5$ thì số nhân với hình trong gương được $5$, muốn quay về ta phải chia cho $5$, và các cạnh có thể không còn là số nguyên.

## Làm gì với một cặp suýt đúng

Giờ đến dòng thứ hai trên cửa. Với tám mươi ba thửa ruộng, ở đó có cặp $(9;\ 1)$. Độ lệch của nó là $81-83=-2$, vì thế mới có chữ "suýt". Nó không phải là đáp số. Nhưng độ lệch thì nhân với nhau, vậy cứ cho nó cưới chính nó xem sao. Đứa con là $(81+83;\ 9+9)=(164;\ 18)$, và độ lệch phải là $(-2)\cdot(-2)=4$.

Cả hai cạnh của đứa con đều là số chẵn. Cắt đôi mỗi cạnh, thì độ lệch, vốn làm bằng các bình phương, chỉ còn một phần tư. Ta được cặp $(82;\ 9)$ với độ lệch $1$. Thử lại nhé: $6724=6723+1$. Alice lau chữ "suýt" đi.

Vậy là một cặp gần đúng cũng đáng giữ. Độ lệch $-1$ chỉ cần một đám cưới: $(-1)\cdot(-1)=1$. Độ lệch $2$ hoặc $-2$ cần một đám cưới và một nhát cắt, mà nhát cắt nào cũng thành công. Cạnh lớn mới là $x^2+d\,y^2$. Vì $d\,y^2$ chỉ hơn kém $x^2$ có $2$ đơn vị, nên cạnh ấy bằng $2x^2$ thêm hoặc bớt $2$, là số chẵn. Cạnh nhỏ mới $2xy$ cũng chẵn.

| $d$ | Cặp | Độ lệch | Cưới chính nó | Độ lệch | Rồi sao nữa |
|---:|---:|---:|---:|---:|---|
| 2 | $(1;\ 1)$ | −1 | $(3;\ 2)$ | 1 | xong |
| 83 | $(9;\ 1)$ | −2 | $(164;\ 18)$ | 4 | chia đôi: $(82;\ 9)$ |
| 6 | $(3;\ 1)$ | 3 | $(15;\ 6)$ | 9 | chia ba: $(5;\ 2)$ |
| 61 | $(8;\ 1)$ | 3 | $(125;\ 16)$ | 9 | cạnh lẻ một phần ba mét |

Dòng cuối của bảng chính là dòng thứ ba trên cửa. Với sáu mươi mốt thửa, cặp nhỏ gần đúng nhất là $(8;\ 1)$, có độ lệch $64-61=3$. Con của nó có độ lệch $9$. Muốn đưa $9$ về $1$ thì phải chia cả hai cạnh cho ba. Với sáu thửa thì chia được, như hàng ngay phía trên cho thấy: $25=24+1$. Nhưng $125$ không chia hết cho ba. Gặp độ lệch $3$ thì phải thử, và với sáu mươi mốt thì hỏng.

![Hình 4. Ba cặp cưới chính mình. Hai đứa con cứu được, đứa thứ ba có cạnh không chia hết cho 3.](figs/04-vi.svg)

## Số chữ số đúng tăng gấp đôi

Trong truyện trước, phân số $x/y$ nằm sát $\sqrt d$. Vậy hãy cho $(3;\ 2)$ cưới chính nó, rồi cho đứa con cưới chính nó, cứ thế mãi, mỗi lần lại viết phân số ra. Những chữ số in đậm trùng với $\sqrt2$, số bắt đầu bằng $1{,}41421356237309$.

| Cặp | Phân số viết thập phân | Số chữ số đúng |
|---:|---|---:|
| $(3;\ 2)$ | **1**,5 | 1 |
| $(17;\ 12)$ | **1,41**6666 | 3 |
| $(577;\ 408)$ | **1,41421**5686 | 6 |
| $(665\,857;\ 470\,832)$ | **1,41421356237**4689 | 12 |

Mỗi đám cưới làm số chữ số đúng tăng khoảng gấp đôi. Sai số của phân số $x/y$ vào khoảng $1$ chia cho $2\sqrt2\,y^2$. Với $(17;\ 12)$ thì đó là khoảng $1/407$. Con của nó có cạnh nhỏ $2\cdot17\cdot12=408$. Hai số gần nhau như vậy không phải ngẫu nhiên: $x$ gần bằng $\sqrt2\,y$, nên $2xy$ gần bằng $2\sqrt2\,y^2$. Còn sai số của chính đứa con là $1$ chia cho $2\sqrt2\cdot408^2$, vậy là nhỏ hơn $1/408^2$. Trước sai khoảng một phần bốn trăm, giờ sai chưa đến một phần của bốn trăm nhân bốn trăm. Vì thế số chữ số đúng tăng gấp đôi.

![Hình 5. Số chữ số đúng sau mỗi đám cưới. Mỗi lần tăng khoảng gấp đôi.](figs/05-vi.svg)

Trong này còn giấu một quy tắc rất cũ. Phân số của đứa con là $(x^2+2y^2)/(2xy)$, đúng bằng số nằm chính giữa $x/y$ và $2y/x$, vì $x^2/(2xy)$ là một nửa số thứ nhất, còn $2y^2/(2xy)$ là một nửa số thứ hai. Từ $\tfrac32$ và $\tfrac43$ ta được $\tfrac{17}{12}$. Nếu một trong hai số hơi lớn hơn căn thì số kia hơi nhỏ hơn, và điểm giữa tốt hơn hẳn cả hai. Số kế tiếp, $577/408$, nằm trong những quy tắc dựng bàn thờ có từ hơn hai nghìn năm trước.

## Con đường đã đi

![Hình 6. Từ phép cộng hỏng đến đám cưới, chiếc gương và những lần chữa.](figs/06-vi.svg)

Bà công chứng viên cụp ô và ghi các đám cưới trong ngày vào mục thời tiết. Trên cửa nhà kho, giữa dòng thứ nhất và dòng thứ hai, vẫn còn chỗ cho mấy câu thơ:

::: {.verse}
**Giữ lấy một cặp**

| Cộng vào thì hỏng cả đôi,
| Nhân lên, căn gặp căn rồi hết căn.
| Mặt gương giải nỗi băn khoăn:
| Nhân xong đổi dấu, khó khăn gì đâu.
| Dấu kia đổi trước, nhân sau,
| Hai đường rồi cũng gặp nhau một nhà.
| Lệch hai thì chữa được mà,
| Lệch ba có lúc chữa ra, có không.
| Cặp đầu tiên, vẫn chờ mong:
| Sáu mươi mốt thửa, long đong kiếm hoài.
:::

Dòng thứ ba vẫn thế, một mảng gỗ bóng loáng không có chữ nào. Chỉ cần một đáp số cho số sáu mươi mốt là có cả cầu thang, nhưng chẳng ai làm lễ cưới được cho một cặp chưa tìm thấy. Có nơi nào cất giữ những cặp đầu tiên không?

## Bí mật toán học

> **Phép hợp thành.** Cho $d>0$ là số nguyên không phải số chính phương. **Chuẩn** của $x+y\sqrt d$ là
>
> $$N(x+y\sqrt d)=(x+y\sqrt d)(x-y\sqrt d)=x^2-d\,y^2$$
>
> Với mọi số nguyên $x,y,u,v$ ta có $N(\alpha\beta)=N(\alpha)\,N(\beta)$, trong đó $\alpha=x+y\sqrt d$ và $\beta=u+v\sqrt d$. Viết đầy đủ, đẳng thức này là
>
> $$\begin{gathered}(x^2-d\,y^2)(u^2-d\,v^2)\\=(xu+d\,yv)^2-d\,(xv+yu)^2\end{gathered}$$
>
> **Do đó các nghiệm của $x^2-d\,y^2=1$ lập thành một nhóm.** Tích của hai nghiệm là một nghiệm, nhân với $(1;\ 0)$ thì không thay đổi gì, và $(x;\ -y)$ gỡ lại việc của $(x;\ y)$. Người làm toán gọi $(1;\ 0)$ là **phần tử đơn vị** và gọi $(x;\ -y)$ là **nghịch đảo** của $(x;\ y)$.

Cách đọc các ký hiệu: $\alpha$ và $\beta$, đọc là an-pha và bê-ta, là tên gọi tắt của hai số có chứa căn. $N$ là cái mà trong truyện ta gọi là độ lệch. Từ số $x+y\sqrt d$ bao giờ cũng đọc lại được cặp $(x;\ y)$, vì $\sqrt d$ là số vô tỉ, tức là không viết được thành phân số, nên hai cặp khác nhau không bao giờ cho cùng một số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một cặp viết thành một số | Bước dọc cạnh gạch và bước theo đường chéo | Nhân hai cặp với nhau |
| Phép hợp thành | Chiếc hộp bốn ngăn, trong một ngăn căn biến mất | Tạo đáp số mới từ hai đáp số cũ |
| Số liên hợp | Chiếc gương đổi một dấu | Hiểu vì sao độ lệch nhân với nhau |
| Nhóm các đáp số | Cầu thang đi lên được và đi xuống được | Đi từ đáp số này sang đáp số kề bên rồi trở lại |
| Chữa một cặp | Cho cặp suýt đúng cưới chính nó, rồi cắt đôi | Dùng được độ lệch $-1$, $2$ và $-2$, đôi khi cả số khác |

## Thử nghĩ xem

1. Một cặp có độ lệch $1$ cưới một cặp có độ lệch $-1$. Con của chúng có độ lệch bao nhiêu? Hãy thử với $(3;\ 2)$ và $(1;\ 1)$ cho hai thửa ruộng.
2. Khi $d=4$, số $x+y\sqrt4$ chính là $x+2y$. Phần nào của truyện hỏng ở đó?
3. Cho $(3;\ 2)$ cưới hình trong gương của nó là $(3;\ -2)$ thì được gì?

::: {.answers}
**Lời giải.** 1. Độ lệch là $1\cdot(-1)=-1$. Đứa con là $(3+4;\ 3+2)=(7;\ 5)$, và $49-50=-1$. Một cặp như thế có cưới bao nhiêu đáp số cũng không thành đáp số, vì dấu trừ còn nguyên. Nó cần một cặp thứ hai cũng mang dấu trừ. 2. Không còn đọc lại được cặp số từ con số nữa: $(3;\ 0)$ và $(1;\ 1)$ đều cho $3$. Căn không phải số vô tỉ, nên phần nguyên và phần căn nhập vào nhau. 3. Được $(9-8;\ -6+6)=(1;\ 0)$, nghiệm tầm thường. Lên một bậc rồi xuống một bậc thì về đúng chỗ đang đứng.
:::

## Ghi chú lịch sử

**Những đám cưới đầu tiên.** Quy tắc tạo cặp mới từ hai cặp cũ có trong cuốn sách mà nhà thiên văn Ấn Độ Brahmagupta viết năm 628, ở thành phố Bhillamala, ngày nay là Bhinmal. Quy tắc ấy tên là *samasa*, nghĩa là hợp lại. Ông biết rằng chỉ cần có độ lệch $-1$, $2$ hoặc $-2$ là đủ, và ông cũng có cách cho $4$ và $-4$. Một trong các ví dụ của ông là $83$ thửa ruộng, với đúng cách chữa trên cánh cửa nhà kho. Hơn một nghìn năm sau, các nhà toán học châu Âu mới tìm lại được quy tắc này.

*Nguồn: MacTutor, "Pell's equation" và "Brahmagupta".*

**Căn bậc hai làm bằng dây.** Cổ hơn nữa là các bộ Sulbasutra, những quy tắc của Ấn Độ để dựng bàn thờ bằng dây và cọc. Hai bộ trong số đó dạy cách lấy đường chéo của hình vuông: lấy một đơn vị, thêm một phần ba của nó, thêm một phần tư của phần ba ấy, rồi bớt đi một phần ba mươi tư của phần tư này. Tính ra là $1+\tfrac13+\tfrac1{12}-\tfrac1{408}$, tức là $577/408$, phân số thứ ba trong bảng của ta. Sách không nói người ta tìm ra nó bằng cách nào. Hai bước đầu dừng ở $17/12$, nên có lẽ phân số ấy đã được biết đến trước.

*Nguồn: MacTutor, "The Indian Sulbasutras".*
