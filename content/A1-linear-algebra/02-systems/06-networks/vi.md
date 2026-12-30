---
title: Thành phố đường ống
form: 2
quote: "Tôi vào ở A, ra ở B. Quãng ở giữa là chuyện riêng của tôi."
by: "Chú vịt gỗ số 17, lúc bị tra hỏi"
---

Ngài thị trưởng để lạc mất một ít nước. Nước chảy vào thành phố bao nhiêu, ngài biết rõ. Nước ra ở các vòi bao nhiêu, ngài cũng biết rõ. Nhưng có một đường ống chạy ngay dưới phòng ngủ của ngài, và cứ đêm đến là ống kêu ù ù. Ngài muốn biết bao nhiêu nước đang chảy dưới gầm giường mình, và ai cho phép.

Thế là ngài mời kỹ sư cấp nước đến. Đó là một bà đi ủng cao su, cắp theo tấm bản đồ, và trông mặt thì biết những chuyện giường chiếu kiểu này bà đã nghe nhiều rồi. Giáo sư đến để xem thành phố, còn Alice và Oliver đến để xem đôi ủng.

![Hình 1. Bản đồ của bà kỹ sư. Các con số là số thùng nước mỗi phút. Ống z chạy dưới giường ngài thị trưởng.](figs/01-vi.svg)

Toàn bộ nước vào ở quảng trường $A$, mỗi phút $100$ thùng. Các nhà quanh quảng trường $B$ lấy $40$ thùng, quanh quảng trường $C$ lấy $60$ thùng. Chỗ nước vào hay ra khỏi thành phố gọi là **cổng**: một cổng vào ở $A$, hai cổng ra ở $B$ và $C$. Nối các quảng trường là ba đường ống nằm sâu dưới mặt đường. Mỗi ống chảy bao nhiêu thì không ai ghi lại. Người thợ xây hồi ấy vội quá, đã lát đường lên trên mất rồi.

## Một trăm con vịt

"Cứ nhìn là biết," Oliver nói.

Cậu ra hiệu đồ chơi ôm về một trăm con vịt gỗ, rồi thả tất cả vào ống ở $A$, rất trật tự, trong vòng một phút. Lát sau, bốn mươi con chui ra ở $B$, sáu mươi con chui ra ở $C$, con nào cũng ướt và vui vẻ. Oliver đếm hai lượt rồi ghi lại mọi điều cậu vừa biết được. Đó đúng là những điều bà kỹ sư đã nói từ đầu.

::: {.verse}
**Một trăm con vịt**

| Một trăm vịt gỗ chui vào,
| Đường ngầm tối mịt, lao xao một hồi.
| Bốn mươi con đến B rồi,
| Sáu mươi con nữa lên ngồi cổng C.
| Hỏi rằng: "Theo ống nào về?"
| Vịt ta ướt sũng, chẳng hề hé môi.
| Vào ra đếm đủ thế thôi,
| Còn trong lòng đất, nước trôi lối nào?
:::

Nhưng đàn vịt đã cho thấy một điều. Dọc đường không mất con nào, cũng không thêm con nào. Nước chảy vào một quảng trường bao nhiêu thì phải chảy ra bấy nhiêu, vì đó chỉ là chỗ các ống gặp nhau, không giữ nước lại được. Điều này gọi là **bảo toàn**, và chỗ các ống gặp nhau gọi là một **nút**.

Vậy mỗi quảng trường cho một phương trình. Trong ba ống nước chảy theo hướng nào thì chưa ai biết. Ta cứ chọn trước chiều mũi tên, chọn sai thì sau này dấu trừ sẽ báo. Gọi $x$ là lưu lượng, tức số thùng mỗi phút, chảy từ $A$ đến $B$, gọi $y$ là lưu lượng từ $A$ đến $C$, và $z$ là lưu lượng từ $B$ đến $C$, tức là dưới gầm giường.

| Quảng trường | Chảy vào | Chảy ra | Phương trình |
|---|---:|---:|---|
| $A$ | $100$ | $x+y$ | $x+y=100$ |
| $B$ | $x$ | $40+z$ | $x-z=40$ |
| $C$ | $y+z$ | $60$ | $y+z=60$ |

![Hình 2. Ở quảng trường B, x thùng chảy vào. Trong đó 40 thùng đến các nhà, còn z thùng chảy tiếp sang C.](figs/02-vi.svg)

## Ba phương trình mà chỉ có hai điều mới

Ba ẩn, ba phương trình. Oliver đã cầm sẵn bút để ghi câu trả lời cho ngài thị trưởng. Cô bé Alice thì ngồi khử.

$$\left[\begin{array}{ccc|c}1&1&0&100\\1&0&-1&40\\0&1&1&60\end{array}\right]\;\longrightarrow\;\left[\begin{array}{ccc|c}1&1&0&100\\0&-1&-1&-60\\0&0&0&0\end{array}\right]$$

Hàng cuối là $0=0$. Một trong ba phương trình suy ra được từ hai phương trình kia. Muốn thấy rõ, ta cộng phương trình của $B$ với phương trình của $C$. Khi ấy $z$ mất đi, vì nước rời $B$ cũng chính là nước đến $C$. Còn lại $x+y=100$, đúng là phương trình của $A$. Đã canh hai quảng trường thì không cần đến quảng trường thứ ba cũng biết ở đó ra sao.

Vậy hạng là $2$, và có $3-2=1$ ẩn tự do. Ta chọn $z=t$ thì được

$$x=40+t,\qquad y=60-t,\qquad z=t.$$

Thật không may cho ngài thị trưởng. Đường ống của ngài lại đúng là cái ống muốn chọn bao nhiêu cũng được.

Nếu các con số không khớp nhau, phép khử cũng nhận ra. Giả sử ở $C$ chỉ đếm được $55$ thùng. Khi ấy $B$ và $C$ cộng lại cho $x+y=95$, còn $A$ cho $x+y=100$. Hàng cuối là $0=-5$, và hệ vô nghiệm. Nước chảy kiểu gì cũng không ra được những số ấy. Hoặc ở đâu đó mỗi phút đang mất năm thùng nước, hoặc có người đếm nhầm.

## Nước chạy vòng quanh

Alice vẽ ba bản đồ, ứng với $t=0$, $t=25$ và $t=60$. Đứng ngoài mà nhìn thì ba bản đồ giống hệt nhau.

| Dưới giường, $z=t$ | $x$ | $y$ | Vào ở $A$ | Ra ở $B$ | Ra ở $C$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 40 | 60 | 100 | 40 | 60 |
| 25 | 65 | 35 | 100 | 40 | 60 |
| 60 | 100 | 0 | 100 | 40 | 60 |

![Hình 3. Ba cách nước có thể chảy. Số đo ở các cổng lần nào cũng như nhau.](figs/03-vi.svg)

Bản đồ thứ nhất và bản đồ thứ hai khác nhau chỗ nào? Cô trừ từng ống một: ống $x$ thêm $25$, ống $y$ bớt $25$, ống $z$ thêm $25$. Nhưng bớt $25$ thùng từ $A$ đến $C$ thì cũng như thêm $25$ thùng từ $C$ về $A$. Vậy phần chênh nhau là một dòng nước chảy từ $A$ đến $B$, từ $B$ đến $C$, rồi từ $C$ lại về $A$, thành một vòng.

$$\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}40\\60\\0\end{pmatrix}+t\begin{pmatrix}1\\-1\\1\end{pmatrix}$$

Cột số thứ nhất là một bản đồ có thể xảy ra. Cột số thứ hai là một nghiệm của hệ thuần nhất, khi không có gì vào và không có gì ra. Cái vòng về lại chỗ cũ hôm trước nay đã thành đường ống thật. Nước chạy vòng thì vào quảng trường nào cũng lại ra khỏi quảng trường ấy, nên ở các cổng chẳng thấy dấu vết gì.

Một mạng lưới lớn hơn thì có mấy lưu lượng tự do? Giả sử mạng lưới liền một khối, và ta lắp dần từng ống. Trước hết lấy những ống nối tất cả các nút với nhau mà chưa có vòng nào, như cành của một cái cây. Ống đầu nối hai nút, mỗi ống sau thêm một nút mới, nên với $k$ nút thì cần $k-1$ ống. Trong cái cây ấy không có gì tự do: nút ở đầu cành chỉ có một ống, nên biết ngay lưu lượng của ống ấy, rồi biết ống kế tiếp, cứ thế cho đến hết. Bây giờ lắp thêm các ống còn lại. Ống nào cũng nối hai nút vốn đã thông nhau, nên khép thêm một vòng mới và cho thêm một lưu lượng tự do. Vậy số lưu lượng tự do bằng số ống trừ số nút rồi cộng một. Ở đây là $3-3+1=1$.

![Hình 4. Bản đồ thứ hai trừ bản đồ thứ nhất. Chỉ còn lại một vòng 25 thùng.](figs/04-vi.svg)

## Tiếng ù ù ban đêm

Giả sử ống nào cũng lắp van một chiều để nước chỉ chảy được theo hướng mũi tên. Khi ấy lưu lượng nào cũng không thể âm. Từ $y=60-t$ suy ra $t$ nhiều nhất là $60$, và ít ra ngài thị trưởng cũng có một giới hạn: từ $0$ đến $60$ thùng. Nhưng thành phố không có van. Hồi ấy tiền chỉ đủ mua van hoặc lập một dàn kèn đồng, và thành phố có một dàn kèn đồng.

Vậy phải đo thêm một lần nữa. Ngài thị trưởng đem ra cái đồng hồ nước tốt nhất, định lắp ở cổng $C$ cho dễ với tới. Bà kỹ sư lắc đầu. Đồng hồ lắp ở cổng thì chỉ nói lại con số $60$ mà thôi. Phải lắp vào một ống nằm trên vòng kín. Khi đó ống nào cũng được, vì cả ba ống đều có $t$, và biết một lưu lượng là suy ra hai lưu lượng kia.

![Hình 5. Đồng hồ lắp ở cổng chỉ nhắc lại con số đã biết. Đồng hồ lắp trên bất kỳ ống nào của vòng kín thì cho biết mọi lưu lượng.](figs/05-vi.svg)

Người ta đào đường ở chỗ ống $x$, nơi phải nhổ ít luống hoa nhất, rồi đợi đến đêm. Đúng mười một giờ, tiếng ù ù bắt đầu. Ở các cổng không có gì thay đổi, các nhà vẫn lấy $40$ và $60$ thùng. Vậy mà đồng hồ chỉ $115$.

"Đồng hồ hỏng rồi," Oliver nói. "Cả thành phố chỉ có một trăm thùng chảy vào thôi mà."

Nhưng Alice ngồi tính. Từ $x=40+t=115$ suy ra $t=75$, và khi đó $y=60-75=-15$. Nếu là bài toán mua bánh thì cô đã gạch đi. Ở đây, dấu trừ cho biết hướng chảy. Mũi tên của $y$ vẽ từ $A$ đến $C$, còn nước thì chảy từ $C$ về $A$. Mỗi phút có mười lăm thùng cứ chạy vòng quanh dưới lòng thành phố, vì thế nước qua ống $x$ còn nhiều hơn nước vào cổng.

![Hình 6. Bản đồ ban đêm. Nước trong ống y chảy ngược mũi tên, và 15 thùng chạy vòng quanh.](figs/06-vi.svg)

Lúc ấy bà kỹ sư mới nhớ ra trong ống $z$ có một cái máy bơm cũ, nằm đúng dưới gầm giường. Có người đã bật máy lên nhân một cuộc diễu hành.

## Trong dây điện cũng thế

Dòng điện cũng theo luật của đàn vịt. Vào một nút dây bao nhiêu thì ra bấy nhiêu, nên mỗi vòng dây khép kín cũng có một dòng tự do. Nhưng dây điện còn có luật thứ hai. Sức đẩy làm dòng điện chạy gọi là **điện áp**. Đi theo một vòng kín, pin cấp bao nhiêu điện áp thì các bóng đèn dọc đường dùng hết đúng bấy nhiêu. Thế là mỗi vòng cho thêm một phương trình. Đã biết pin và biết các bóng đèn thì không còn gì tự do nữa, và ta tính được các dòng điện mà không cần đồng hồ đo.

| Mạng lưới | Thứ chạy trong đó | Tại mỗi nút |
|---|---|---|
| Ống nước | số thùng mỗi phút | vào = ra |
| Đường phố | số xe mỗi giờ | vào = ra, nếu không ai đỗ lại |
| Dây điện | số ampe | vào = ra |
| Sổ thu chi | số tiền | vào = ra, nếu ghi đủ mọi khoản |

## Con đường đã đi

![Hình 7. Từ tấm bản đồ đến một lần đo duy nhất.](figs/07-vi.svg)

::: {.verse}
**Vòng kín**

| Nước vào thì nước ra,
| Cổng nào cũng đếm rõ.
| Riêng nước chạy vòng quanh,
| Cổng thưa rằng: không có.
|
| Muốn biết, xin đặt thêm
| Một đồng hồ, một chỗ,
| Ngay trên vòng kín kia:
| Mọi ống đều sáng tỏ.
|
| Còn đặt ở ngoài cổng,
| Đồng hồ tốt đến đâu
| Cũng chỉ nghe nhắc lại
| Điều đã biết từ lâu.
:::

Thế là ngài thị trưởng có câu trả lời. Ban ngày nước muốn chảy thế nào thì chảy, và cứ nhìn đồng hồ là biết. Ban đêm, mỗi phút có $75$ thùng chảy dưới giường ngài, và người cho phép chính là ngài, vì cuộc diễu hành do ngài ra lệnh. Người ta tắt máy bơm, và sáng hôm sau ngài than rằng im ắng quá, không sao ngủ được.

Bà kỹ sư cuộn bản đồ lại. Bà bảo đây chỉ là bản nhỏ, để cho khách xem. Bản đồ cả nước thì treo ở văn phòng bà. Trên đó có một trăm nghìn đường ống, và số phương trình cũng xấp xỉ chừng ấy. Với ba đường ống, Alice chỉ phải trừ hàng hai lần. Với một trăm nghìn thì mất bao lâu?

## Bí mật toán học

> **Bảo toàn.** Tại mỗi nút của một mạng lưới, tổng lưu lượng chảy vào bằng tổng lưu lượng chảy ra. Mỗi nút cho một phương trình tuyến tính.
>
> **Phụ thuộc.** Trong một mạng lưới liên thông, một trong các phương trình ở nút suy ra được từ những phương trình còn lại. Với $k$ nút thì hạng là $k-1$, vì trong $p$ ẩn chỉ có $p-k+1$ ẩn tự do. Nếu tổng lượng vào khác tổng lượng ra thì hệ vô nghiệm.
>
> **Lưu lượng tự do.** Với $p$ ống và $k$ nút thì có $p-k+1$ ẩn tự do, mỗi ống khép thêm một vòng mới ứng với một ẩn. Nghiệm tổng quát là
>
> $$\text{một cách chảy}+\text{các dòng chạy vòng}.$$
>
> Lưu lượng âm nghĩa là chảy ngược mũi tên. Đo một lưu lượng chỉ có ích nếu trong lưu lượng ấy có ẩn tự do.

Mỗi ống là một ẩn, mỗi nút là một phương trình. "Liên thông" nghĩa là từ nút nào cũng đi được đến mọi nút khác theo đường ống. Các cổng không tính là ống, vì lưu lượng ở đó đã biết.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bảo toàn tại nút | Vào bao nhiêu vịt, ra bấy nhiêu vịt | Lập phương trình từ một tấm bản đồ |
| Thừa một phương trình | Canh hai quảng trường, biết luôn quảng trường thứ ba | Không tưởng điều nhắc lại là điều mới |
| $0=-5$ | Vào 100 thùng mà chỉ ra 95 thùng | Biết có chỗ rò hoặc có người đếm nhầm mà chưa cần đào đường |
| Lưu lượng tự do | Nước chạy vòng quanh | Biết rằng có một lưu lượng mà đo ở cổng thì không thể biết |
| Lưu lượng âm | Mũi tên vẽ ngược chiều | Nhìn dấu mà biết hướng |
| Lần đo có ích | Đồng hồ nằm trên một ống của vòng kín | Đào đường đúng chỗ |

## Thử nghĩ xem

1. Hai con đường dẫn vào một ngã tư, tổng cộng $80$ xe mỗi giờ. Hai con đường dẫn ra, một đường có $35$ xe mỗi giờ. Đường kia có bao nhiêu xe?
2. Vẫn ở thành phố trong truyện, đồng hồ lắp trên ống $y$ chỉ $70$. Ống $x$ và ống $z$ chảy bao nhiêu, theo hướng nào?
3. Một mạng lưới liên thông có bốn quảng trường và năm ống. Cần ít nhất mấy đồng hồ đo?

::: {.answers}
**Lời giải.** 1. $80-35=45$ xe mỗi giờ, nếu không xe nào đỗ lại ở ngã tư. 2. Từ $60-t=70$ suy ra $t=-10$. Vậy $x=30$, còn trong ống $z$ mỗi phút có $10$ thùng chảy từ $C$ về $B$. 3. Có $5-4+1=2$ lưu lượng tự do. Cần hai đồng hồ, và phải đặt sao cho cái thứ hai không chỉ nhắc lại điều cái thứ nhất đã báo.
:::

## Ghi chú lịch sử

**Một sinh viên và những dòng điện.** Gustav Robert Kirchhoff công bố hai định luật của mình năm 1845, khi còn là sinh viên ở Königsberg. Định luật thứ nhất nói rằng tổng các dòng điện đi vào một nút bằng tổng các dòng điện đi ra. Định luật thứ hai nói về các vòng kín: trong mỗi vòng, tổng các suất điện động bằng tổng các độ giảm điện áp dọc đường. Nhờ hai định luật này, muốn tính các dòng điện thì chỉ việc giải các phương trình đại số.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gustav Robert Kirchhoff", MacTutor.*

**Bảy cây cầu.** Một mạng lưới khác ở chính thành phố ấy đã đi vào toán học từ một thế kỷ trước. Königsberg có bảy cây cầu. Có thể dạo một vòng mà qua mỗi cầu đúng một lần không? Năm 1736, Leonhard Euler công bố một bài báo chứng minh rằng không thể. Trong câu hỏi này, xa hay gần không quan trọng. Điều quan trọng là ở mỗi nơi có bao nhiêu cây cầu gặp nhau. Các phương trình của ta ở quảng trường cũng thế, chẳng cần biết đường ống dài bao nhiêu.

*Nguồn: J. J. O'Connor và E. F. Robertson, "A history of Topology", MacTutor.*
