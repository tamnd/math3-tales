---
title: Một con diều, hai con số
form: 2
quote: "Tôi từng lên hai trăm mét, và từng kéo hai cân. Chưa ai hỏi tôi cả hai chuyện trong cùng một ngày."
by: "Con diều xanh, móc thứ ba tính từ cửa sổ"
---

Bác thợ diều có hai cuốn sổ, và hai cuốn ấy biết hết mọi chuyện về một trăm con diều của bác, chỉ không biết con nào là con nào. Sổ nâu ghi độ cao của các con diều, xếp từ thấp đến cao. Sổ xanh ghi sức kéo của chúng trên dây, cũng xếp từ nhỏ đến lớn. Trước kia mỗi con diều có một tấm thẻ ghi đủ hai số. Nhưng một trăm tấm thẻ thì bừa bộn, còn hai cuốn sổ thì gọn gàng. Thế là bác chép thẻ vào sổ, rồi đem thẻ đi nhóm lò sưởi.

Sáng thứ hai, có thư của ông trưởng bến cảng. Ông cần diều treo đèn cho đầu cầu tàu. Diều phải lên được 300 mét, thấp hơn thì tàu không thấy. Diều chỉ được kéo nhiều nhất 2 kilôgam, vì cậu bé giữ dây còn nhỏ. Bác có bao nhiêu con như thế?

Bác mở sổ nâu, mở sổ xanh, nhìn sang cuốn này rồi lại nhìn sang cuốn kia, rất lâu. Cô bé Alice và cậu Oliver cũng lên chơi, vì sáng nay gác diều ấm lạ. Vậy là bao nhiêu con?

![Hình 1. Bác thợ diều với cuốn sổ nâu và cuốn sổ xanh. Những tấm thẻ nằm trong lò.](figs/01-vi.svg)

## Hai cuốn sổ nói được gì

Bác đo độ cao tròn đến hàng trăm mét, đo sức kéo tròn đến kilôgam. Đếm lại thì hai cuốn sổ nói thế này:

| | 1 | 2 | 3 | Tổng |
|---|---:|---:|---:|---:|
| Sổ nâu: độ cao, tính bằng trăm mét | 27 | 37 | 36 | 100 |
| Sổ xanh: sức kéo, tính bằng kilôgam | 25 | 45 | 30 | 100 |

Vậy có 36 con lên được 300 mét, và $25+45=70$ con kéo nhiều nhất 2 kilôgam. Oliver lấy 36 phần trăm của 70, được hơn 25 một chút.

Alice thì xếp một trăm que diêm thành hàng. Cô đánh dấu 36 que cho những con bay cao, tính từ bên trái, rồi đánh dấu 70 que cho những con kéo nhẹ, tính từ bên phải. Thế là $36+70=106$ dấu trên chỉ 100 que, nên ít nhất 6 que mang cả hai dấu. Sau đó cô đánh dấu những con kéo nhẹ cũng từ bên trái, và lần này cả 36 que đều có hai dấu. Dời từng dấu một, cô đi được qua mọi số nguyên ở giữa.

![Hình 2. Cùng hai cuốn sổ, xếp theo hai cách. Cách thứ nhất có 6 con vừa bay cao vừa kéo nhẹ. Cách thứ hai có 36 con.](figs/02-vi.svg)

Hai cuốn sổ cho phép 6 con, hoặc 36 con, hoặc bất cứ số nào ở giữa, mà không nói là số nào. Con số 25 của Oliver cũng nằm trong khoảng ấy. Muốn tin nó thì phải có lý do, mà trong sổ không có lý do nào.

Chỉ còn cách thả lại tất cả. Lần này bác thợ diều ghi cả hai số vào chung một bảng. Mất ba ngày.

| | Cao 1 | Cao 2 | Cao 3 | Tổng |
|---|---:|---:|---:|---:|
| **Kéo 3** | 1 | 8 | 21 | 30 |
| **Kéo 2** | 9 | 23 | 13 | 45 |
| **Kéo 1** | 17 | 6 | 2 | 25 |
| **Tổng** | 27 | 37 | 36 | 100 |

Ông trưởng bến cảng mua được $13+2=15$ con, ít hơn Oliver tưởng khá nhiều. Càng lên cao gió càng mạnh, nên phần lớn những con bay cao cũng kéo khỏe. Các tấm thẻ biết điều ấy, còn hai cuốn sổ thì không.

::: {.verse}
**Tro**

| Sổ nâu thuộc độ cao diều,
| Sổ xanh sức kéo bao nhiêu cũng rành.
| Hỏi xem ghép cặp sao thành,
| Nâu quay sang hỏi, sổ xanh lắc đầu.
|
| Thẻ kia biết cả từ lâu,
| Mỗi con một thẻ, cạnh nhau hai dòng.
| Thẻ đem nhóm bếp lửa hồng,
| Ấm căn gác nhỏ, mà không nói gì.
:::

## Một con diều, một điểm

Tất cả diều treo chung trong một tấm lưới lớn. Bác thợ diều nhắm mắt lấy một con, nên con nào cũng có xác suất $\frac1{100}$. Con diều trong tay bác có một độ cao và một sức kéo, mà bác chưa biết. Ở Chương 3, một con số do may rủi quyết định gọi là một biến ngẫu nhiên. Ở đây có hai biến ngẫu nhiên, và cả hai đến từ cùng một lần lấy.

Gọi độ cao là $X$, sức kéo là $Y$. Hai số đi với nhau thành **cặp** $(X;\ Y)$, còn gọi là một vector ngẫu nhiên. Mỗi lần lấy cho một điểm trên mặt phẳng, $X$ tính sang phải, $Y$ tính lên trên. Có 13 con cao 3 và kéo 2, nên

$$P(X=3,\,Y=2)=\frac{13}{100}.$$

Dấu phẩy đọc là "và": đây là xác suất để con diều lấy ra có độ cao 3 và sức kéo 2.

![Hình 3. Mỗi con diều là một chấm, những con giống nhau đứng cùng một chỗ. Đơn hàng của ông trưởng bến cảng là một vùng của mặt phẳng.](figs/03-vi.svg)

Trong hình này, đơn hàng là một vùng. Vùng ấy gồm các điểm có $X=3$ và $Y\le2$, và 15 trong 100 chấm nằm ở đó. Vậy con diều lấy ra hợp ý ông trưởng bến cảng với xác suất $\frac{15}{100}$. Cứ như thế, mỗi vùng của mặt phẳng có một xác suất: đếm số chấm trong vùng rồi chia cho 100. Quy tắc cho mỗi vùng một xác suất gọi là **phân phối đồng thời** của $X$ và $Y$.

Tiệm giày cũng cần đúng thứ ấy. Một danh sách chiều dài và một danh sách chiều rộng của mọi bàn chân không cho biết phải đặt bao nhiêu đôi vừa dài vừa hẹp.

## Cái bảng "nhiều nhất"

Đơn hàng hay dùng chữ "nhiều nhất". Thứ ba tuần sau, có người hỏi mua diều chơi ở ban công, cao nhiều nhất 200 mét, kéo nhiều nhất 2 kilôgam. Đó là bốn ô, $17+6+9+23=55$. Để khỏi phải cộng mỗi lần có người hỏi, bác thợ diều lập một bảng thứ hai. Ở mỗi ô, bác ghi số con diều có độ cao không quá số của cột và sức kéo không quá số của hàng.

| | Cao nhiều nhất 1 | nhiều nhất 2 | nhiều nhất 3 |
|---|---:|---:|---:|
| **Kéo nhiều nhất 3** | 27 | 64 | 100 |
| **Kéo nhiều nhất 2** | 26 | 55 | 70 |
| **Kéo nhiều nhất 1** | 17 | 23 | 25 |

Ở Chương 3 ta đã gặp bảng như thế cho một con số. Với hai con số, nó gọi là **hàm phân phối đồng thời**. Viết bằng xác suất thì

$$F(x;\,y)=P(X\le x,\,Y\le y).$$

Hàm này ứng với một góc của mặt phẳng: tính tất cả những gì nằm bên trái và bên dưới điểm $(x;\ y)$. Chẳng hạn $F(2;\ 2)=\frac{55}{100}$.

Hãy nhìn hàng trên cùng, 27, 64, 100. Không con diều nào kéo quá 3 kilôgam, nên đòi hỏi về sức kéo ở hàng này con nào cũng đạt, và đây là bảng "nhiều nhất" của riêng độ cao. Cột bên phải, đọc từ dưới lên là 25, 70, 100, là của riêng sức kéo. Vậy hai cuốn sổ vẫn còn đó, nằm ở mép bảng.

Từ bảng này có tìm lại được từng nhóm diều không? Giả sử ai đó muốn diều cao hơn 1 và kéo hơn 1. Alice cầm bút chì, chỉ dùng bốn con số. Số diều cao nhiều nhất 3 và kéo nhiều nhất 3 là 100. Bớt đi 27 con cao nhiều nhất 1, bớt đi 25 con kéo nhiều nhất 1. Khi ấy 17 con vừa thấp vừa nhẹ đã bị bớt hai lần, nên phải cộng trả một lần:

$$100-27-25+17=65.$$

Bảng thứ nhất cũng nói vậy: $23+8+13+21=65$.

![Hình 4. Quy tắc bốn góc. Phần bị bớt hai lần được cộng trả một lần.](figs/04-vi.svg)

Hình chữ nhật nào cũng tính được như thế, với cùng lý do. Nếu $a<b$ và $c<d$ thì

$$\begin{aligned}&P(a<X\le b,\;c<Y\le d)\\&\quad=F(b;\,d)-F(a;\,d)-F(b;\,c)+F(a;\,c).\end{aligned}$$

## Âm hai mươi con diều

Oliver không muốn mỗi lần có thêm một trăm con diều lại chờ ba ngày. Cậu ngồi vào bàn, tự nghĩ ra một bảng "nhiều nhất". Cậu bảo chỉ cần số tăng dần sang phải và tăng dần lên trên, vì nới giới hạn ra thì số diều không thể giảm. Đây là một phần của bảng ấy:

| | Cao nhiều nhất 2 | nhiều nhất 3 |
|---|---:|---:|
| **Kéo nhiều nhất 3** | 60 | 70 |
| **Kéo nhiều nhất 2** | 20 | 50 |

Số có tăng sang phải, có tăng lên trên. Rồi bác thợ diều hỏi trong đó có mấy con cao 3 và kéo 3. Quy tắc bốn góc trả lời: $70-60-50+20=-20$.

![Hình 5. Bảng của Oliver tăng theo cả hai chiều. Vậy mà có một ô chứa âm hai mươi con diều.](figs/05-vi.svg)

"Bác từng thiếu diều," bác thợ diều nói, "nhưng chưa bao giờ thiếu đến mức này."

Với một con số, Chương 3 đòi hỏi hàm "nhiều nhất" tăng từ gần 0 đến gần 1. Ở chỗ nhảy, như từ 27 lên 64 tại độ cao 2, hàm lấy ngay giá trị phía trên. Với hai con số có thêm một điều kiện: dù chọn hình chữ nhật nào, quy tắc bốn góc cũng không được cho ra số âm.

## Con diều rơi ở đâu cũng được

Hôm sau, một sợi dây đứt. Con diều rơi xuống bãi cỏ sau gác diều, một hình vuông mỗi cạnh 100 mét. Lấy cạnh ấy làm 1, và giả sử không chỗ nào trên bãi được ưu tiên. Khi ấy xác suất của một vùng là diện tích của nó. Ở Chương 1, với một con số giữa 0 và 1, xác suất là độ dài.

Bây giờ cặp số là chỗ diều rơi, và không lập bảng được nữa. Có quá nhiều chỗ, mà mỗi điểm riêng lẻ có diện tích 0, nên có xác suất 0. Các vùng thì vẫn có xác suất. Ở một góc bãi có cái cọc buộc một con dê, dây dài 100 mét. Con dê đi tới được một phần tư hình tròn bán kính 1. Vậy nó gặp con diều với xác suất

$$\frac{\pi\cdot1^2}4\approx0{,}785.$$

Hàm $F$ cũng vẫn còn. Với $x$ và $y$ giữa 0 và 1, vùng ở góc là hình chữ nhật có hai cạnh $x$ và $y$, nên $F(x;\ y)=xy$. Chẳng hạn $F(0{,}5;\ 0{,}6)=0{,}3$.

![Hình 6. Trên bãi cỏ, xác suất là diện tích. Bên trái là phần tư hình tròn của con dê, bên phải là vùng góc của điểm (0,5; 0,6).](figs/06-vi.svg)

Phần tư hình tròn không phải hình chữ nhật. Nhưng ta lấp được nó bằng những hình chữ nhật nhỏ, sát mép thì dùng hình nhỏ hơn nữa, và quy tắc bốn góc cho xác suất của từng hình. Vậy $F$ cũng biết xác suất của con dê. Hàm $F$ luôn xác định trọn vẹn phân phối đồng thời, cho mọi vùng mà ta gán được xác suất. Điều này ở đây ta tạm tin, chứng minh thuộc về tập sách về độ đo (N6).

## Con đường đã đi

![Hình 7. Từ hai cuốn sổ đến một cái bảng.](figs/07-vi.svg)

Đến lúc này, tờ giấy có hai cái bảng đã đầy phép tính và dấu tay, nên bác thợ diều lấy một tờ sạch. Buổi sáng bác chép các tổng ở mép từ hai cuốn sổ, buổi tối chép chín ô bên trong. Bảng "nhiều nhất" thì bác bỏ qua, vì lúc nào cũng cộng lại được từ bảng thứ nhất. Bác nhóm lò bằng tờ giấy cũ, rồi đặt tờ mới dưới cửa sổ cho khô mực. Mặt gỗ ở đó còn ấm nắng, mà con mèo Euclid thì cả ngày đi tìm một chỗ ấm.

Nếu một phần của bảng mất đi thì phần còn lại giúp ta tìm lại được bao nhiêu?

## Bí mật toán học

> **Cặp:** hai biến ngẫu nhiên $X$ và $Y$ của cùng một phép thử tạo thành một vector ngẫu nhiên $(X;\ Y)$, tức là một điểm ngẫu nhiên trên mặt phẳng.
>
> **Phân phối đồng thời:** cho mỗi vùng $B$ của mặt phẳng (mỗi tập Borel) một xác suất $P((X;\ Y)\in B)$.
>
> **Hàm phân phối đồng thời:** $F(x;\ y)=P(X\le x,\,Y\le y)$. Hàm này xác định hoàn toàn phân phối đồng thời.
>
> **Quy tắc bốn góc:** với $a<b$ và $c<d$
>
> $$\begin{aligned}&P(a<X\le b,\;c<Y\le d)\\&\quad=F(b;\,d)-F(a;\,d)-F(b;\,c)+F(a;\,c)\ge0.\end{aligned}$$
>
> **Từng số riêng:** khi $y$ tăng ra vô cực, $F(x;\ y)$ tiến đến $P(X\le x)$. Khi $x$ tăng ra vô cực, nó tiến đến $P(Y\le y)$. Hai hàm riêng này không xác định được $F$.

Dấu $\in$ đọc là "thuộc". Tập Borel là tập dựng được dần từ các hình chữ nhật. Số bước có thể vô hạn, miễn là đánh số được bước 1, bước 2, bước 3 và cứ thế. Mọi vùng ta vẽ được đều thuộc loại này. Chương 1 đã kể vì sao không thể lấy tất cả các tập.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cặp $(X;\ Y)$ | Một bàn tay, một con diều, hai con số | Hỏi về cả hai số cùng một lúc |
| Phân phối đồng thời | Những chấm trong một vùng của mặt phẳng | Trả lời mọi câu hỏi về cả hai số |
| $F(x;\ y)$ | Một cái góc mở về bên trái và xuống dưới | Trả lời "nhiều nhất" mà không phải đếm lại |
| Quy tắc bốn góc | Bớt hai lần thì cộng trả một lần | Từ $F$ tìm ra mọi hình chữ nhật |
| Không bao giờ âm | Âm hai mươi con diều của Oliver | Biết một bảng như thế có tồn tại được không |
| Hai danh sách riêng | Hai cuốn sổ và một nắm tro ấm | Nhớ điều mà chúng không nói |

## Thử nghĩ xem

1. Có bao nhiêu con diều cao 2 và kéo ít nhất 2? Hãy tìm từ bảng thứ nhất, rồi từ bảng "nhiều nhất".
2. Ông trưởng bến cảng đổi ý: cao 3 và kéo 1. Theo hai cuốn sổ, con số ấy nhỏ nhất và lớn nhất là bao nhiêu?
3. Trên bãi cỏ, xác suất để con diều rơi vào chỗ có $0{,}25<X\le0{,}75$ và $0{,}2<Y\le0{,}6$ là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Theo bảng thứ nhất: $23+8=31$. Theo bảng kia: $64-27-23+17=31$, với bốn góc của $1<X\le2$ và $1<Y\le3$. 2. Sổ ghi 36 con cao 3 và 25 con kéo 1. Vì $36+25$ nhỏ hơn 100 nên có thể không con nào có cả hai, và nhiều nhất là cả 25 con. Con số thật là 2. 3. Đó là diện tích $0{,}5\cdot0{,}4=0{,}2$. Với $F(x;\ y)=xy$, quy tắc bốn góc cũng cho $0{,}45-0{,}15-0{,}15+0{,}05=0{,}2$.
:::

## Ghi chú lịch sử

**Mỗi người năm mươi chín con số.** Cỡ áo váy trước kia thường chỉ dựa vào một số đo là vòng ngực. Cục Kinh tế Gia đình (Bureau of Home Economics) ở Washington muốn biết như thế có đủ không. Từ tháng 7 năm 1939 đến tháng 6 năm 1940, người ta cân 14 698 phụ nữ và đo mỗi người ở 58 chỗ, và 59 con số của một người nằm trên cùng một tờ phiếu. Nhờ vậy Ruth O'Brien và William Shelton lập được những bảng cho từng cặp số đo. Họ thấy rằng phụ nữ có vòng ngực 46 hay 47 inch trung bình không cao hơn phụ nữ có vòng ngực 32 inch. Để chia cỡ, họ đề nghị dùng hai số cùng lúc: chiều cao và cân nặng.

*Nguồn: R. O'Brien và W. C. Shelton, "Women's Measurements for Garment and Pattern Construction", Bộ Nông nghiệp Hoa Kỳ, Miscellaneous Publication 454, 1941.*
