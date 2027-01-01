---
title: Đường cong nào hợp với trà?
form: 2
quote: "Một nghìn lần ghé quán thì có một lần tôi ra về trước khi đến."
by: "Một vị khách do phân phối chuẩn bịa ra"
---

Ở quán trà, chẳng ai bị mời về bao giờ. Bà chủ quán chỉ ghi lại mỗi người khách ngồi bao lâu, và bà đã ghi được một nghìn người. Bà ghi vì tiếng cồng. Chín giờ tối, mọi cánh cửa trong thị trấn đều đóng lại, vì con cọp già ở Chương 1 đi dạo vào giờ ấy. Ai còn ở trong quán lúc ấy thì ngủ lại trên ghế dài, cần một cái chăn.

Tối nào có nhạc, ba mươi người khách đến lúc bảy rưỡi. Ai ngồi quá 90 phút thì đến chín giờ vẫn còn ở đó. Trung bình một lần ghé quán dài 45 phút, độ lệch chuẩn là 15. Oliver cho rằng người ngồi lâu đến thế hiếm lắm, chẳng cần bàn. Vậy trong quán có cần để sẵn chăn không?

![Hình 1. Danh sách, chiếc đồng hồ chỉ chín giờ và cái ghế dài. Quán cần mấy cái chăn?](figs/01-vi.svg)

## Bốn đường cong cho một danh sách

Ông thanh tra trải danh sách ra bàn, xếp một nghìn lần ghé quán vào từng nhóm rộng 15 phút. Người ta vẽ các nhóm thành cột, và *diện tích* của cột là tỉ lệ khách trong nhóm. Hình vẽ như thế gọi là **biểu đồ tần suất** (tiếng Anh là histogram). Mật độ cũng có diện tích, nên ta đem nó ướm vào các cột được. (Danh sách này do máy tính tạo ra, số khởi đầu là 5.)

Chương này có sẵn bốn đường cong để thử. Đường nào cũng chỉnh được cho kỳ vọng bằng 45, và ba đường chỉnh được cả độ lệch chuẩn cho bằng 15. Khi ấy đường phẳng chạy từ 19 đến 71 phút. Ngọn đồi là $N(45;\ 15^2)$. Phân phối gamma có kỳ vọng $\frac r\lambda$ và phương sai $\frac r{\lambda^2}$. Lấy kỳ vọng chia cho phương sai thì $r$ mất đi, chỉ còn $\lambda$. Ở đây phương sai là $15^2=225$, vậy $\lambda=\frac{45}{225}=\frac15$, rồi từ $\frac r\lambda=45$ suy ra $r=9$. Với ngọn đèn chỉ có một con số để chọn, và khi kỳ vọng là 45 thì độ lệch chuẩn cũng là 45.

| Số phút | 0 đến 15 | 15 đến 30 | 30 đến 45 | 45 đến 60 | 60 đến 75 | 75 đến 90 | trên 90 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Danh sách** | **6** | **137** | **393** | **306** | **121** | **30** | **7** |
| Đường phẳng | 0 | 211 | 289 | 289 | 211 | 0 | 0 |
| Ngọn đèn | 283 | 203 | 146 | 104 | 75 | 54 | 135 |
| Ngọn đồi | 23 | 136 | 341 | 341 | 136 | 21 | 1 |
| Gamma | 4 | 149 | 392 | 301 | 118 | 30 | 7 |

(Các số đều đã làm tròn, nên có hàng cộng lại thành 999 hay 1001.) Đường phẳng không biết đến những lần ghé quán thật ngắn hay thật dài. Ngọn đèn thì bảo phần đông khách vừa ngồi đã đứng lên, vì đèn không nhớ gì, kể cả chuyện vừa mới bắt đầu. Cả hai bị loại.

Còn lại hai đường. Đường gamma ở nhóm nào cũng sát với danh sách. Ngọn đồi cũng không tệ: có phần giữa, có hai sườn, bề rộng gần đúng, chỗ lệch nhiều nhất là 52 người trong 1000. Oliver bỏ phiếu cho ngọn đồi, vì ai cũng biết ngọn đồi.

![Hình 2. Vẫn những cột ấy, vẽ bốn lần. Đường phẳng và ngọn đèn không khớp. Ngọn đồi và đường gamma thoạt nhìn thì khớp. Bảy người ngồi quá 90 phút chỉ làm thành một cột thấp đến mức khó nhìn ra.](figs/02-vi.svg)

Có một lý do để thích đường gamma mà không dính gì đến các cột. Với $r=9$ và $\lambda=\frac15$, đó là thời gian đợi cho xong chín việc nhỏ, mỗi việc trung bình năm phút: chào hỏi, cất mũ, tách thứ nhất, chuyện thời tiết, tách thứ hai, cứ thế cho đến lúc đi tìm cái ô. Đó mới chỉ là một câu chuyện, nhưng chuyện ấy có thể có thật. Còn ngọn đồi thì làm một điều không thể có: dành diện tích $0{,}00135$ cho những lần ghé quán ngắn hơn 0 phút.

::: {.verse}
**Hai đường cong**

| Hai đường ướm thử một trang,
| Nhìn qua vừa vặn, gọn gàng như nhau.
| Cồng vang, ai vẫn ngồi lâu?
| Đường nghiêng: bảy vị. Đồi sau: một người.
| Đồi thêm một kẻ nực cười,
| Chưa vào đến cửa đã rời quán đi.
:::

## Khi đã muộn

Ở quãng giữa của hình, hai đường cong chỉ khác nhau chút ít. Nhưng cái chăn không nằm ở quãng giữa. Chăn là chuyện của những người ngồi quá 90 phút, và ở đó ngọn đồi có diện tích $0{,}00135$, đường gamma có $0{,}0071$. Trên giấy, cả hai trông như chẳng có gì. Vậy mà số này gấp năm lần số kia.

![Hình 3. Đoạn cuối của hai đường cong, vẽ cao lên bốn mươi lần. Quá 90 phút, diện tích dưới đường gamma gấp năm lần diện tích dưới ngọn đồi.](figs/03-vi.svg)

Bao nhiêu tối có nhạc thì có người ngồi quá giờ? Hãy giả định ba mươi lần ghé quán độc lập với nhau. Xác suất để không ai quá giờ là $0{,}99865^{30}$ theo ngọn đồi và $0{,}9929^{30}$ theo đường gamma.

| | Ngọn đồi | Gamma |
|---|---:|---:|
| Một người còn ngồi sau chín giờ | 0,00135 | 0,0071 |
| Ít nhất một trong ba mươi người | 0,04 | 0,19 |
| Nói bằng lời | 25 tối có một tối | chừng 5 tối có một tối |

Theo ngọn đồi, cái chăn cứ nằm yên trên gác xép. Theo đường gamma, cứ chừng năm tuần lại cần đến chăn một lần. Danh sách thì đứng về một phía: trong một nghìn lần có bảy người quá giờ. Nếu ngọn đồi đúng thì chỉ nên có một hoặc hai người. Xác suất để có từ bảy người trở lên là một tổng nhị thức như ở Chương 5, và chỉ chừng 5 phần 10 000.

Vậy một đường cong khớp ở chỗ đông khách vẫn có thể nói sai ở chỗ vắng khách, và đứng ở giữa thì không thấy được. Ai hỏi về chuyện hiếm thì phải nhìn vào đoạn cuối của đường cong. Ở đó danh sách rất mỏng, và bảy người khách thì ít quá để phân xử. Vậy đường gamma chưa được chứng minh là đúng, chỉ là đến giờ khớp hơn.

## Những người khách chưa từng đến

Alice muốn nhìn thấy một buổi tối như thế, chứ không chỉ biết xác suất. Nhưng mỗi tuần chỉ có một tối có nhạc, và cô không định đợi hai mươi năm. Có thể bịa ra những người khách ngồi lâu đúng như khách thật không?

Các công cụ tạo ngẫu nhiên thường chỉ cho một loại số: số $U$ bất kỳ giữa 0 và 1, số nào cũng như số nào. Đó là ấm nước của Chuyện 6.1. (Máy tính tính những số này theo một quy tắc. Chúng chỉ cư xử giống như ngẫu nhiên, nên gọi là số giả ngẫu nhiên.) Phần còn lại cần đến hàm phân phối $F(t)$, xác suất để đến thời điểm $t$ lần ghé quán đã kết thúc. Hàm này leo từ 0 lên 1. Chương 3 đã đọc ngược đường cong này, và bây giờ ta cũng làm thế:

$$T=F^{-1}(U).$$

Số $-1$ nhỏ ở đây nghĩa là đọc ngược hàm $F$, không phải là một chia cho $F$. Nói bằng lời: chọn một độ cao $U$, đi ngang sang đường cong, rồi đi thẳng xuống thời gian $T$.

![Hình 4. Mười độ cao cách đều nhau, và những lần ghé quán ứng với chúng. Chỗ nào đường cong dốc, các lần ghé quán nằm sát nhau.](figs/04-vi.svg)

Trong hình, các độ cao là $0{,}05;\ 0{,}15;\ \dots;\ 0{,}95$, và các lần ghé quán là 23, 30, 34, 38, 42, 45, 49, 54, 60 và 72 phút. Tám trong mười lần ấy nằm từ 30 đến 60 phút, dù chẳng độ cao nào được chuộng hơn. Đường cong dốc ở chỗ mật độ lớn, và đoạn dốc thì hứng được nhiều độ cao.

Vì sao cách này đúng? Lần ghé quán bịa ra không dài quá $t$ khi và chỉ khi độ cao $U$ không vượt quá $F(t)$. Vì $U$ phân phối đều, xác suất của điều đó là độ dài từ 0 đến $F(t)$, tức chính là $F(t)$. Vậy những người khách bịa ra có đúng phân phối mà ta muốn.

Với ngọn đèn thì tính ngược được. Từ $1-e^{-\lambda T}=U$ ta có $e^{-\lambda T}=1-U$, rồi $-\lambda T=\ln(1-U)$, và vì thế

$$T=-\frac{\ln(1-U)}\lambda.$$

Với kỳ vọng 10 tháng, các số $0{,}12$; $0{,}65$ và $0{,}97$ biến thành những ngọn đèn cháy $1{,}3$; $10{,}5$ và $35{,}1$ tháng. Không được gặp số $U=1$, vì $\ln0$ không tồn tại. Nhiều máy tính thỉnh thoảng cho ra số 0 nhưng không bao giờ cho ra số 1, vì vậy ở đây người ta viết $1-U$ chứ không viết $U$.

Ngọn đồi không có công thức tính ngược. Ta phải dò trong bảng diện tích: lấy điểm giữa của một đoạn, xem diện tích thừa hay thiếu, giữ lại nửa đúng, rồi lặp lại. Sau hai mươi lần, đoạn ấy ngắn đi một triệu lần. Có một phân phối rồi thì tìm được những phân phối khác, nhờ các cách pha chế của chương này.

| Muốn có | Cách làm |
|---|---|
| Một lúc bất kỳ giữa $a$ và $b$ | $a+(b-a)\,U$ |
| Một ngọn đèn | $-\ln(1-U)/\lambda$ |
| Một tách trà | $\mu+\sigma Z$, với $Z$ đọc ngược từ bảng |
| Người khách thứ $r$, một lần ghé quán | cộng $r$ ngọn đèn |
| Người thứ năm trong chín người khách một ngày | xếp chín số $U$ theo thứ tự, lấy số thứ năm |
| Tiền phạt, độ dốc, viên đường | $Z^2$, $\ Z_2/Z_1$, $\ e^Z$ |

## Một nghìn buổi tối

Bây giờ máy tính cho 1000 buổi tối trôi qua, mỗi tối 30 người khách bịa, một lần theo đường gamma và một lần theo ngọn đồi (số khởi đầu là 1).

| Số người quá giờ trong một tối | 0 | 1 | 2 | ít nhất một |
|---|---:|---:|---:|---:|
| Số tối theo đường gamma | 802 | 176 | 22 | 198 |
| Số tối theo ngọn đồi | 963 | 37 | 0 | 37 |

Ta chờ đợi chừng 190 và 40. Với đường gamma, những số đếm như thế thường xê dịch chừng 12, vậy là hợp. Ta xem được từng buổi tối một, và hỏi được cả những câu mà ta không có công thức. Chẳng hạn: bao nhiêu tối cần đến hai cái chăn? Ở đây là 22 tối trong 1000.

![Hình 5. Một nghìn buổi tối bịa ra từ mỗi đường cong, mỗi ô vuông là một tối. Ô tô màu là tối có người quá giờ, ô sẫm là tối có hai người.](figs/05-vi.svg)

Nhưng hãy nhìn hàng thứ hai. Ở đó máy tính không làm sai điều gì. Cho nó một triệu buổi tối theo ngọn đồi, nó sẽ trả lời $0{,}04$ hết sức cẩn thận, và với quán này câu trả lời vẫn sai. Khách bịa ra không biết gì hơn đường cong đã sinh ra họ. Họ không chữa được một đường cong sai, và họ không biết rằng ông thợ bánh mì và vợ lúc nào cũng về cùng nhau.

## Con đường đã đi

![Hình 6. Từ một danh sách đến những buổi tối bịa ra.](figs/06-vi.svg)

::: {.verse}
**Đọc ngược**

| Chạm tay lên trục đứng,
| Cao thấp mặc tình cờ.
| Đi ngang, rồi rẽ xuống,
| Thêm một khách trong mơ.
|
| Khách bịa đông nườm nượp,
| Chẳng vơi tách trà nào.
| Đường cong mà vẽ lệch
| Thì khách biết làm sao?
:::

Bà chủ quán lấy hai cái chăn từ gác xép xuống. Tối hôm ấy, khi tiếng cồng vang lên, trong phòng còn đúng một người khách. Đó là ông thanh tra, đến từ 8 giờ 34 phút sáng và vẫn chưa viết xong báo cáo.

Tính đến chín giờ là 12 tiếng 26 phút. Alice hỏi đường gamma xác suất của một lần ghé quán dài từ ngần ấy trở lên. Câu trả lời có 51 số 0 sau dấu phẩy rồi mới đến một chữ số khác. Con số ấy chẳng nói được gì nhiều về ông. Ông đến để làm việc chứ không phải để uống trà, còn đường cong chỉ biết những người khách giống như trong danh sách.

Ông nằm xuống ghế dài, và trước khi ngủ ông ngước nhìn ngọn đèn, rồi nhìn cây nến bên cửa sổ. Ông bảo ở sở của ông, thứ gì cũng được thay trước khi hỏng. Trong hai thứ này, thay sớm thứ nào thì đáng tiền?

## Bí mật toán học

> **Đọc ngược:** cho $F$ là hàm phân phối tăng liên tục, giữa hai đầu không có bậc và không có đoạn nằm ngang, và $U$ có phân phối đều từ 0 đến 1. Khi đó $T=F^{-1}(U)$ có hàm phân phối $F$, vì
>
> $$\mathbb P(T\le t)=\mathbb P(U\le F(t))=F(t).$$
>
> **Phân phối mũ:** $T=-\frac1\lambda\ln(1-U)$.
>
> **Biểu đồ tần suất:** diện tích của một cột là tỉ lệ dữ liệu trong nhóm ấy, nên so được với diện tích dưới một mật độ.

Quy tắc này cũng đúng với những đường cong có bậc và có đoạn nằm ngang. Khi đó phải hiểu $F^{-1}(u)$ là chỗ đầu tiên đường cong đạt tới độ cao $u$. Trong chương này, mật độ nào cũng cho một đường cong không có những chỗ như vậy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Biểu đồ tần suất | Một nghìn lần ghé quán thành những cột | Ướm một đường cong vào danh sách |
| Chỉnh các số của một phân phối | $\frac{45}{225}=\frac15$, rồi $r=9$ | Tìm $\lambda$ và $r$ từ kỳ vọng và phương sai |
| Đoạn cuối của đường cong | Chín giờ ai còn ở đây? | Những câu hỏi về chuyện hiếm |
| Đọc ngược | Đi ngang sang đường cong, rồi đi xuống | Bịa ra giá trị cho một phân phối |
| Cách pha chế | Cộng đèn, bình phương sai số, xếp thứ tự các số | Phân phối mới từ phân phối cũ |
| Giới hạn của khách bịa | Một triệu buổi tối từ một đường cong sai | Nghi ngờ cả đường cong, không chỉ số đếm |

## Thử nghĩ xem

1. Lấy đường cong ngọn đèn với kỳ vọng 45 phút. Độ cao $U=0{,}5$ ứng với lần ghé quán dài bao lâu?
2. Làm thế nào để bịa ra thời gian đợi người khách thứ năm của buổi sáng, khi trung bình sáu phút có một người?
3. Một người bạn mô phỏng bằng ngọn đồi và gặp một lần ghé quán dài $-3$ phút. Bạn ấy sửa thành 0 rồi làm tiếp. Cách đó chữa được gì, và không chữa được gì?

::: {.answers}
**Lời giải.** 1. $-45\ln(1-0{,}5)\approx31{,}2$ phút. Đó là trung vị, vì một nửa số độ cao nằm dưới $0{,}5$. 2. Lấy năm số $U_1,\dots,U_5$ rồi cộng năm thời gian đợi $-6\ln(1-U_k)$. 3. Không còn lần ghé quán nào ngắn hơn 0. Nhưng đầu kia của đường cong vẫn như cũ: quá 90 phút, số khách tính ra vẫn chỉ bằng một phần năm số thật.
:::

## Ghi chú lịch sử

**Những cột có tên.** Karl Pearson đặt ra từ "histogram", tức biểu đồ tần suất. Từ này xuất hiện trong một bài giảng của ông ở Gresham College tháng 11 năm 1891. Trong một bài báo năm 1895, ông giải thích ở chú thích cuối trang: đó là những cột mà diện tích biểu thị tần số trong khoảng ở đáy cột.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (H)".*

**Người bệnh chơi bài.** Năm 1946, Stanislaw Ulam đang dưỡng bệnh và ngồi chơi bài một mình. Ông tự hỏi xác suất để một ván bài Canfield với 52 lá đi được đến cùng là bao nhiêu. Câu hỏi ấy đưa ông đến ý nghĩ thử thật nhiều ván bịa ra, thay vì tính. Năm 1949, ông và Nicholas Metropolis công bố một bài báo về cách làm này, "The Monte Carlo Method".

*Nguồn: J. J. O'Connor và E. F. Robertson, "Stanislaw Marcin Ulam", MacTutor History of Mathematics.*
