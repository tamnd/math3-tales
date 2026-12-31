---
title: Không phải xác suất mà là độ dày
form: 2
quote: Về con số một rưỡi, chúng tôi đã nhận được một lá đơn rưỡi. Nửa lá sau là để phàn nàn về con dấu.
by: Văn phòng cảng
---

Oliver thay cổ áo sạch để ngồi viết đơn khiếu nại. Trong chòi có treo một tờ giấy, trên đó Alice đã tính giờ vào bến của tàu thư, và bên cạnh chỗ 4 giờ 10 ghi con số 1,5. Xác suất một rưỡi, Oliver viết, là trái mọi phép tắc. Xác suất lớn nhất cũng chỉ bằng 1. Cậu yêu cầu viên quản lý cảng cho gỡ tờ giấy xuống, hoặc phải giải thích.

Lá đơn đi theo chuyến đò kế tiếp. Trong lúc chờ trả lời, mọi người có thời gian ngồi xem kỹ tờ giấy.

## Bốn đống trong sổ của cảng

Tàu thư phải vào bến lúc 4 giờ 10, ở một cầu cảng không có dây xích. Tàu thường sớm một chút hoặc muộn một chút, nhưng không bao giờ lệch quá nửa giờ. Về 320 chuyến tàu thư, sổ của cảng ghi:

| Giờ vào bến | từ 3h40 | từ 3h55 | từ 4h10 | từ 4h25 |
|---|---:|---:|---:|---:|
| Số tàu trong mười lăm phút ấy | 50 | 110 | 110 | 50 |
| Phần trong tất cả các tàu | 5/32 | 11/32 | 11/32 | 5/32 |

Trông không giống chuyến đò trưa ở truyện 3.4. Ở đó xác suất đứng thành cột tại 0, 1, 2 và 3. Ở đây không thời điểm nào có cột. Nếu nhìn đồng hồ đủ kỹ thì trong cả cuốn sổ không có hai chuyến tàu nào vào đúng cùng một lúc. Đồng hồ càng tinh thì các đống càng vỡ ra thành những đống nhỏ hơn, rồi nhỏ hơn nữa.

Vì thế Alice không hỏi có bao nhiêu xác suất nằm *tại* một thời điểm. Cô hỏi xác suất được *trải ra* thế nào.

## Phết mứt lên ổ bánh dài một giờ

Hãy hình dung một ổ bánh mì bắt đầu từ 3 giờ 40 và kết thúc lúc 4 giờ 40. Toàn bộ xác suất, tức là 1, là một hũ mứt. Phải phết hết hũ mứt ấy lên bánh. Không cần phết đều tay. Quanh 4 giờ 10 thì phết dày, càng ra hai đầu càng mỏng, sao cho khớp với cuốn sổ.

Gọi $x$ là độ trễ tính bằng giờ: $x=0$ là 4 giờ 10, hai đầu bánh là $-\tfrac12$ và $\tfrac12$. Muốn một đường cong cao ở giữa và hạ xuống 0 ở hai đầu thì đơn giản hơn cả là $c\left(\tfrac14-x^2\right)$, với một số $c$ nào đó. Mứt có đúng hình này: đó là giả thiết của Alice, và cô chọn vì nó đơn giản.

Nhưng $c$ thì không được chọn tùy ý, vì phải dùng vừa hết hũ mứt. Diện tích dưới đường $\tfrac14-x^2$ là bao nhiêu? Riêng số $\tfrac14$ cho một hình chữ nhật dài 1, cao $\tfrac14$, diện tích $\tfrac14$. Từ đó phải bớt đi diện tích dưới đường $x^2$. Tập N1 đã tính diện tích này bằng cách cắt nó thành những dải mỏng dần: từ 0 đến $b$ là $\tfrac{b^3}3$. Với $b=\tfrac12$ thì được $\tfrac1{24}$, nửa bên trái cũng chừng ấy nữa, cả hai là $\tfrac1{12}$. Vậy còn lại $\tfrac14-\tfrac1{12}=\tfrac3{12}-\tfrac1{12}=\tfrac16$. Muốn được 1 thì $c$ phải bằng 6, và độ dày là

$$f(x)=6\left(\tfrac14-x^2\right)=\tfrac32-6x^2$$

![Hình 1. Mứt trên ổ bánh. Bốn hình chữ nhật là cuốn sổ của cảng, diện tích mỗi hình bằng phần ghi trong bảng. Đường cong là mô hình của Alice. Cả hai đều có diện tích 1.](figs/01-vi.svg)

Giữa hai thời điểm có bao nhiêu mứt? Đó chính là xác suất để tàu vào bến trong quãng ấy. Từ 0 đến $x$, hình chữ nhật cao $\tfrac32$ có diện tích $\tfrac32x$, còn dưới đường $6x^2$ là $6\cdot\tfrac{x^3}3=2x^3$. Vậy diện tích cần tìm là $\tfrac32x-2x^3$. Với mười lăm phút ngay sau 4 giờ 10, tức là $x=\tfrac14$, ta được $\tfrac38-\tfrac1{32}=\tfrac{11}{32}$, khoảng 0,34. Trong sổ có 110 chuyến trên 320, cũng là $\tfrac{11}{32}$.

Một hàm như $f$ gọi là **hàm mật độ xác suất**, nói gọn là **hàm mật độ**. Hàm này không bao giờ âm, và toàn bộ diện tích phía dưới bằng 1. **Xác suất của một khoảng là diện tích nằm trên khoảng ấy.**

![Hình 2. Xác suất từ 4 giờ 10 đến 4 giờ 25 là phần diện tích đậm hơn. Một thời điểm đơn lẻ là một vạch không có bề rộng, dưới vạch ấy không có diện tích nào.](figs/02-vi.svg)

Còn riêng thời điểm 4 giờ 10? Đó là một vạch không có bề rộng. Mứt ở đó cao thật, nhưng diện tích là chiều cao nhân bề rộng, tức là $1{,}5\cdot0=0$. Vậy xác suất của riêng thời điểm này bằng 0, và tính cả hai đầu của một khoảng hay không thì kết quả vẫn thế.

::: {.verse}
**Một hũ mứt**

| Bánh dài đúng một giờ,
| Hai đầu mỏng, giữa dày.
| Phết kiểu nào thì phết,
| Vẫn một hũ mứt này.
|
| Cắt một lát, có mứt,
| Cắt mỏng, mứt vơi dần.
| Lát không có bề rộng
| Thì chẳng được chia phần.
|
| Thấy mứt dày, đừng vội
| Đoán mình được bao nhiêu.
| Nhân thêm bề ngang lát
| Mới biết ít hay nhiều.
:::

## Lúc 4 giờ 10 mứt dày bao nhiêu?

Vậy con số 1,5 nghĩa là gì? Hãy lấy một khúc bánh có 4 giờ 10 nằm chính giữa, xem trên đó có bao nhiêu mứt, rồi chia cho chiều dài của khúc bánh tính bằng giờ. Sau đó lấy khúc ngắn hơn.

| Chiều dài khúc bánh | Xác suất của khúc | Xác suất trên mỗi giờ |
|---:|---:|---:|
| 60 phút | 1 | 1 |
| 30 phút | 0,6875 | 1,375 |
| 12 phút | 0,296 | 1,48 |
| 6 phút | 0,1495 | 1,495 |
| 2 phút | 0,04998 | 1,4994 |

![Hình 3. Những khúc bánh quanh 4 giờ 10, càng lúc càng ngắn. Xác suất của khúc tiến về 0. Xác suất trên mỗi giờ tiến tới 1,5.](figs/03-vi.svg)

Cột giữa tiến về 0, đúng như phải thế. Cột bên phải tiến tới 1,5. Vậy 1,5 là một độ dày: **xác suất trên mỗi giờ**. Giả sử suốt một giờ mứt đều dày như ở chỗ 4 giờ 10 thì phải cần một hũ rưỡi. Nhưng làm gì có chỗ nào mứt dày như thế suốt cả giờ. Một người đạp xe có thể chạy 30 kilômét một giờ trong năm phút, và chẳng ai hỏi ông ta để 30 kilômét ấy ở đâu.

Quanh 4 giờ 10, độ dày giúp tính nhẩm rất tiện. Với một khúc ngắn, xác suất gần bằng độ dày nhân chiều dài. Hai phút là $\tfrac1{30}$ giờ, nên được $1{,}5\cdot\tfrac1{30}=0{,}05$, còn bảng ghi 0,04998. Với khúc dài thì không dùng được, vì dọc đường độ cao đã thay đổi.

## Thư trả lời của viên quản lý cảng

Thư trả lời có đóng dấu. Ở cảng, thư viết, người ta xem đồng hồ theo phút. Đã có người kiểm tra lại con số, và tính theo phút thì được 0,025 trên mỗi phút. Con số này không lớn hơn 1, nên không có lý do gì để khiếu nại. Bên dưới, bằng nét chữ thật nhỏ, ông viết thêm rằng tính theo ngày thì được 36, nhưng xin đừng đồn ra trong thị trấn.

Ông chỉ đổi đơn vị. Một giờ có 60 phút, nên mỗi phút được một phần sáu mươi số mứt của một giờ: $1{,}5:60=0{,}025$. Một ngày có 24 giờ, và $1{,}5\cdot24=36$. Ổ bánh, mứt và mọi xác suất đều như nhau trong cả ba cách. Hai phút quanh 4 giờ 10 vẫn có xác suất $2\cdot0{,}025=0{,}05$.

![Hình 4. Cùng một ổ bánh, vẽ ba lần. Số ghi trên trục đứng thay đổi theo đơn vị. Diện tích vẫn bằng 1.](figs/04-vi.svg)

Vậy ai ghi độ dày thì phải ghi kèm cả đơn vị.

## Hai đường cong cho một con tàu

Ở truyện 3.3, mọi câu hỏi đều được hàm phân phối $F$ trả lời, đó là xác suất để *đến lúc ấy* tàu đã vào bến. Với tàu thư, $F(x)$ là tất cả số mứt nằm bên trái $x$. Đến 4 giờ 10 là nửa hũ, vì hai bên giống hệt nhau. Sau đó cộng thêm diện tích đã tính ở trên:

$$F(x)=\tfrac12+\tfrac32x-2x^3$$

Đi thêm một quãng nhỏ, dài $h$ giờ, ta được thêm mứt của một lát mỏng, khoảng $f(x)\cdot h$. Vì thế chỗ nào mứt dày thì $F$ dốc, chỗ nào mứt mỏng thì $F$ hầu như không lên. Độ dày là độ dốc của $F$: $F'(x)=f(x)$, ở mọi chỗ mà $f$ không nhảy. Ở trường người ta gọi độ dốc ấy là đạo hàm.

![Hình 5. Phía trên là độ dày, phía dưới là số mứt đếm dồn từ bên trái. Chỗ nào mứt cao nhất thì đường phía dưới dốc nhất.](figs/05-vi.svg)

Có lần cậu bé cọ ván cầu liếm mất mứt ở đúng chỗ 4 giờ 10, chỉ đúng cái vạch không có bề rộng ấy. Ở đó hàm mật độ của cậu bằng 0, còn của Alice bằng 1,5. Diện tích vẫn thế, xác suất cũng vẫn thế. Cả hai đường cong đều mô tả cùng một con tàu, vì vậy một biến ngẫu nhiên có thể có nhiều hàm mật độ.

## Những ổ bánh khác

Tàu muối có thể vào bến bất cứ lúc nào từ 3 giờ 10 đến 5 giờ 10, và những quãng dài bằng nhau thì có khả năng như nhau. Ổ bánh của tàu này dài hai giờ, mứt phết đều, nên chỗ nào cũng dày $\tfrac12$ trên mỗi giờ. Đó là **phân phối đều**. Với ổ bánh từ $a$ đến $b$, độ dày đều là $\tfrac1{b-a}$, vì chiều dài nhân chiều cao phải bằng 1.

Có cả những ổ bánh dài vô tận. Một hũ mứt vẫn đủ, nếu càng ra xa mứt càng mỏng đi đủ nhanh. Chương 6 sẽ cần đến một ổ bánh như thế.

## Những gì không phết ra được

Giờ quay lại tàu dầu đèn, nơi câu hỏi bắt đầu. Trung bình cứ bốn buổi chiều thì ba buổi tàu vào sau 4 giờ 10, và khi ấy giờ vào bến rải đều trên ba giờ kế tiếp. Vậy ba phần tư hũ mứt được phết đều ra ba giờ, mỗi giờ $\tfrac14$. Xác suất của các chuyến tàu muộn nằm ở đó, lập danh sách từng thời điểm thì không thể nào bắt được.

Nhưng xác suất để tàu vào đúng 4 giờ 10 là $\tfrac14$. Ở đó một phần tư hũ mứt nằm trên một vạch không có bề rộng. Không độ dày nào làm được việc ấy, vì dù dày đến đâu thì một thời điểm đơn lẻ vẫn chỉ có xác suất 0. Vậy tàu dầu đèn không có hàm mật độ, và chuyến đò trưa với các cột của mình cũng không.

![Hình 6. Tàu dầu đèn. Lớp mứt phết đều có diện tích 3/4. Cục mứt tại 4 giờ 10 không có bề rộng nên không vẽ thành diện tích được. Mũi tên đánh dấu chỗ của nó, bên cạnh ghi nó nặng bao nhiêu.](figs/06-vi.svg)

Nếu không có cục nào thì có phải lúc nào cũng có hàm mật độ không? Không phải. Năm 1884, Georg Cantor mô tả một đường cong đi từ 0 lên 1, không nhảy lần nào, vậy mà không có hàm mật độ. Trên phần ba chính giữa, đường cong nằm ngang. Còn lại hai khúc, và phần ba chính giữa của mỗi khúc lại nằm ngang, cứ thế mãi không dừng. Sau một lượt, đường cong chỉ còn $\tfrac23$ quãng đường để leo, sau hai lượt còn $\tfrac49$, sau mười lượt còn chưa đến $\tfrac1{50}$. Sách toán làm rõ chuyện này trong bài tập của mục 3.5, còn đoạn kết thì ta tạm tin.

![Hình 7. Đường cong của Cantor. Hình chỉ vẽ được vài lượt đầu. Các đoạn nằm ngang còn tiếp mãi, càng lúc càng ngắn, và rốt cuộc cộng lại dài bằng cả quãng đường.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ các đống tới độ dày, rồi trở lại xác suất.](figs/08-vi.svg)

Oliver đem bức thư có đóng dấu lồng vào khung. Và vì giờ đã biết cách làm việc với các văn phòng, cậu nhận luôn chuyện tàu muối, con tàu phải nộp phí cho cảng theo độ trễ. Phí bằng bình phương của độ trễ. Độ trễ nào không quá một giờ cũng có khả năng như nhau. Vậy mức phí nào cũng thế chứ?

## Bí mật toán học

> Biến ngẫu nhiên $X$ có **hàm mật độ** $f$ nếu $f(x)\ge0$ với mọi $x$ và hàm phân phối của $X$ là
>
> $$F(x)=\int_{-\infty}^x f(t)\,dt\qquad\text{với mỗi }x.$$
>
> Khi đó:
>
> $$\begin{gathered}\int_{-\infty}^{\infty}f(t)\,dt=1,\\ \mathbb P(a<X\le b)=\int_a^b f(t)\,dt,\\ \mathbb P(X=x)=0,\\ F'(x)=f(x)\ \text{ tại nơi } f \text{ liên tục.}\end{gathered}$$
>
> Nếu $f$ liên tục tại $x$ và độ dài $h$ nhỏ thì xác suất $\mathbb P(x<X\le x+h)$ gần bằng $f(x)\cdot h$. Giá trị $f(x)$ không phải là xác suất. Đó là xác suất trên mỗi đơn vị của $x$, và có thể lớn hơn 1.

Cách đọc các ký hiệu: $\int_a^bf(t)\,dt$ là diện tích dưới đường cong $f$ từ $a$ đến $b$. Khi phía dưới ghi $-\infty$, ta bắt đầu từ chỗ càng lúc càng xa về bên trái, và diện tích tiến tới một số cố định, muốn sát số ấy đến đâu cũng được. $F'(x)$ là độ dốc của $F$ tại $x$. "Liên tục" nghĩa là tại chỗ ấy đường cong $f$ không nhảy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Hàm mật độ | Mứt trên ổ bánh dài một giờ | Mô tả một con số có thể nằm bất kỳ đâu trong một khoảng |
| Xác suất là diện tích | Khúc bánh từ 4 giờ 10 đến 4 giờ 25 | Tính xác suất của một khoảng |
| Một thời điểm đơn lẻ | Cái vạch không có bề rộng | Thấy xác suất ở đó bằng 0 |
| Độ dày | Những khúc bánh ngắn dần | Đọc $f(x)$ là xác suất trên mỗi giờ |
| Đơn vị | Bức thư có đóng dấu | Không sợ một con số lớn hơn 1 |
| Độ dốc của $F$ | Hai đường cong của tàu thư | Đi từ đường này sang đường kia |
| Không có mật độ | Mũi tên ở 4 giờ 10 | Trước hết xem có giá trị nào đứng một mình mà vẫn có xác suất không |

## Thử nghĩ xem

1. Giờ vào bến của một con tàu có phân phối đều trên hai mươi phút sau 12 giờ trưa. Độ dày là bao nhiêu trên mỗi giờ? Và bao nhiêu trên mỗi phút?
2. Một mũi phi tiêu cắm vào tấm bia tròn bán kính 1, những phần có diện tích bằng nhau thì có xác suất bằng nhau. Gọi $R$ là khoảng cách tới tâm. Hãy tìm $F(r)$ và hàm mật độ. Vì sao ở tâm mật độ bằng 0, trong khi cắm trúng tâm thì ai cũng thích?
3. Cậu bé vẽ một hàm mật độ cao 1 từ 4 giờ 10 đến 5 giờ 40, còn ở chỗ khác thì bằng 0, đơn vị là giờ. Sai ở đâu, và sửa thế nào?

::: {.answers}
**Lời giải.** 1. Ổ bánh dài $\tfrac13$ giờ, nên độ dày là 3 trên mỗi giờ và $\tfrac1{20}$ trên mỗi phút. 2. Không quá $r$ nghĩa là rơi vào hình tròn nhỏ, chiếm $r^2$ diện tích tấm bia. Vậy $F(r)=r^2$, và hàm mật độ là độ dốc $2r$, với $r$ từ 0 đến 1. Những chỗ gần tâm không hề kém chỗ khác, chỉ là có ít chỗ như thế: vành tròn bán kính nhỏ thì diện tích nhỏ. 3. Một giờ rưỡi với độ cao 1 cho diện tích 1,5, mà diện tích phải bằng 1. Lấy độ cao $\tfrac23$ thì đúng.
:::

## Ghi chú lịch sử

**Đặt tên cho độ dày.** Các nhà toán học đã dùng những đường cong như thế từ lâu trước khi thống nhất được một cái tên. Năm 1912, chữ "Wahrscheinlichkeitsdichte", nghĩa là mật độ xác suất, có trong một cuốn sách tiếng Đức của A. A. Markov. Heinrich Liebmann dịch cuốn này từ tiếng Nga, nên có thể đó là chữ của người dịch. Trong tiếng Anh, J. V. Uspensky năm 1937 nói một biến được phân phối với mật độ là một hàm nào đó, còn Harold Jeffreys dùng cụm từ "probability density" năm 1939. Tên dài hơn, "probability density function", có trong bản tiếng Anh năm 1946 của một cuốn sách của Harald Cramér. Các tên ấy đều mượn từ khối lượng riêng của một sợi dây hay một hòn đá, cũng là một lượng trên mỗi đơn vị chứ chưa phải là khối lượng.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor, University of St Andrews, và mục "Wahrscheinlichkeitsrechnung" của Markov trong thư mục của Internet Archive, đều đọc ngày 31 tháng 12 năm 2026.*
