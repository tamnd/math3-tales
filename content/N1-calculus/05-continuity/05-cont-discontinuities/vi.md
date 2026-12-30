---
title: Bảo tàng những bước nhảy
form: 2
quote: "Xin đừng chạm vào các khoảng hở."
by: "Tấm biển ở cửa bảo tàng"
---

Vé vào bảo tàng giá một đồng, và với một đồng ấy người ta được ngắm những thứ không có ở đó. Ông Gelsoth mở nó trên gác xép của trạm đo nước, vì cái ngăn kéo đựng những tờ giấy hỏng không đóng lại được nữa. Bây giờ chúng treo trên đinh, tờ nào cũng có số, và ở cửa có tấm biển nhắc về các khoảng hở.

![Hình 1. Gác xép vào Chủ nhật đầu tiên. Năm tờ giấy, tờ nào cũng bị đứt ở một chỗ.](figs/01-vi.svg)

Nhưng ông chưa vừa lòng. Bảo tàng thì phải có phòng, mỗi loại một phòng. Mà về những tờ giấy này ông chỉ nói được là chúng không liên tục. Nói thế khác nào xếp chim, cá và ấm trà chung một phòng vì chẳng con nào là ngựa. Có bao nhiêu kiểu đứt? Và đứng trước một tờ giấy, làm sao biết nó thuộc kiểu nào?

## Giá của hai phút

Tờ số một không phải là giấy ghi mực nước. Đó là bảng giá của người cho thuê thuyền, vẽ thành đường cong. Cứ mỗi giờ đã bắt đầu, ông ta lấy $2$ đồng.

![Hình 2. Giá thuê thuyền. Cứ tròn một giờ, giá lại nhảy lên 2 đồng. Chấm đặc thuộc về đường cong, vòng tròn rỗng thì không.](figs/02-vi.svg)

Ai về bến sau $59$ phút thì trả $2$ đồng. Sau $61$ phút thì phải $4$ đồng. Trong truyện trước, bàn tay ở bánh xe sai ít thì nước ao cũng sai ít. Còn ở đây, đồng hồ chạy chậm một chút có thể tốn tiền cả một giờ. Hãy nhìn đường cong quanh số $1$. Đi từ bên trái tới, giá là $2$. Đi từ bên phải tới, giá là $4$. Bên nào cũng có giới hạn, chỉ có điều hai giới hạn khác nhau. Ta viết hai giới hạn ấy là

$$f(1^-)=2\qquad f(1^+)=4$$

với dấu trừ nhỏ cho bên trái và dấu cộng nhỏ cho bên phải. Khi cả hai đều tồn tại mà khác nhau thì chỗ đứt ấy là một **bước nhảy**, và độ lớn của nó là hiệu hai số, ở đây là $4-2=2$.

::: {.verse}
**Người cho thuê thuyền**

| Năm mươi chín phút: hai đồng.
| Sáu mươi mốt phút, tôi không tính hai.
| Khách kêu: chênh có bao dài!
| Thưa, ngay chỗ ấy có cài bậc thang.
|
| Bậc không có dốc mà sang,
| Không hề mặc cả, chẳng màng chờ ai.
| Chuông chưa điểm, giá là hai,
| Điểm rồi là bốn, mời ngài bước lên.
:::

## Người cầm bút lông

Alice đi từ cái đinh này sang cái đinh khác và hỏi tờ nào cũng hai câu ấy. Bạn có giới hạn trái không? Bạn có giới hạn phải không? Cô ghi câu trả lời thành bảng.

| Tờ giấy | Từ bên trái | Từ bên phải | Giá trị tại đó |
|---|---|---|---|
| 1. Thuê thuyền, tại 1 giờ | 2 | 4 | 2 |
| 2. Thứ Hai có vết mực cũ, lúc trưa | 240 | 240 | 318 |
| 3. Thứ Sáu mở cửa đập, lúc trưa | 230 | 238 | 238 |
| 4. Tờ gây cãi nhau, lúc trưa | không có | giấy trắng | không có |
| 5. Cái bể, khi dòng nước bằng 0 | giấy trắng | không có | 0 |

Tờ thứ năm cho biết một dòng nước $g$ mét khối mỗi phút cần bao nhiêu phút để đổ đầy cái bể $12$ mét khối. Đường cong $\frac{12}g$ chạy ra khỏi mép trên tờ giấy khi $g$ tiến về $0$. Với dòng nước cạn, một người ưa gọn gàng nào đó đã ghi $0$ phút.

Trong lúc đó Oliver tìm được một cây bút lông và một lọ mực. Cậu nghĩ đứt là vì ở đó thiếu mực, hoặc mực nằm sai chỗ, nên ai khéo tay thì đến chiều là sửa xong cả bảo tàng. Cậu bắt đầu từ tờ số hai. Cậu lấy màu trắng phủ lên vết mực rồi chấm một chấm nhỏ ở $240$. Và quả thật, tờ giấy lành hẳn. Giá trị và giới hạn là cùng một số, đến Alice cũng không tìm ra chỗ cũ nữa.

![Hình 3. Tờ số hai, trước và sau. Hai bên đồng ý với nhau, nên một giọt mực đúng độ cao là đủ.](figs/03-vi.svg)

Ông Gelsoth thở dài gạch tờ ấy khỏi danh mục, còn Oliver chuyển sang tờ số ba. Ở đó bên trái đi tới với $230$, bên phải đi tới với $238$. Cậu công bằng với cả hai và chấm giọt mực vào giữa, ở $234$.

Số $234$ này ta gặp rồi, nó từng là một lời đoán dở về giới hạn hôm thứ Sáu. Làm giọt mực, nó cũng chẳng khá hơn. Nó cách mọi láng giềng bên trái $4$ xen-ti-mét và cách mọi láng giềng bên phải $4$ xen-ti-mét. Ai ra sai số $3$ thì không khoảng nào cứu được. Chấm cao hơn thì gần bên phải mà xa bên trái, chấm thấp hơn thì ngược lại. Hai bên cách nhau $8$, nên giọt mực luôn cách ít nhất một bên từ $4$ trở lên. Không thứ mực nào chữa được một bước nhảy, có chấm vào đâu cũng vậy.

![Hình 4. Tờ số ba. Giọt mực ở giữa xa cả hai bên.](figs/04-vi.svg)

Nhờ thế Alice có căn phòng thứ nhất. Nếu có giới hạn $L$ mà chỉ giá trị bị thiếu hoặc bị sai thì chỗ đứt ấy **bỏ được**: đặt giá trị bằng $L$, và hàm số liên tục ở đó. Người ta cũng lấp như thế những cái lỗ do phép tính gây ra. Hàm số $\frac{t^2-1}{t-1}$ không có giá trị tại $t=1$, nhưng với mọi $t$ khác nó bằng $t+1$. Cho nó giá trị $2$ tại $1$ thì sẽ chẳng ai vấp ở đó nữa.

Các bước nhảy ở phòng thứ hai. Những gì còn lại vào phòng thứ ba. Ở đó có ít nhất một bên không có giới hạn nào, vì đường cong rung lên như tờ số bốn hoặc bỏ chạy như tờ số năm. Chỗ đứt như thế gọi là **cốt yếu**. Oliver cầm bút lông nhìn tờ số bốn một lúc, rồi cậu đem bút đi rửa.

![Hình 5. Hai câu hỏi, ba căn phòng. Nếu chỉ một bên có giấy vẽ thì chỉ hỏi bên ấy.](figs/05-vi.svg)

Chữ bước nhảy phải dùng cho cẩn thận. Nói chuyện hằng ngày thì cái gì đứt cũng bảo là "nhảy". Trong bảo tàng, bước nhảy là chỗ đứt mà cả hai bên đều có giới hạn, còn tờ giấy gây cãi nhau là chuyện khác.

## Cái thùng chỉ có đầy lên

Dưới một lỗ thủng trên mái có cái thùng hứng nước mưa, sâu $100$ xen-ti-mét, và cũng có một cây bút ghi mực nước của nó. Từ sáng đến chiều mưa rơi vào thùng, lúc vài giọt, lúc ào ào, thỉnh thoảng lại có người trút vào một xô. Chẳng ai múc ra bao giờ. Vì vậy đường cong của nó không bao giờ đi xuống: mực nước lúc sau ít nhất cũng cao bằng lúc trước. Hàm số như thế gọi là hàm số **tăng**.

"Cái này thì khủng khiếp phải biết," Oliver nói. "Bao nhiêu là lần nước bắn, mà mỗi lần một lúc khác nhau!" Cậu chờ gặp đủ mọi kiểu đứt trong đó, có khi còn thêm một kiểu mới. Alice treo tờ giấy lên và hỏi nó hai câu hỏi của mình.

![Hình 6. Cái thùng quanh giữa trưa. Trước trưa các mực nước dồn sát dưới 40, sau xô nước chúng bắt đầu từ 52.](figs/06-vi.svg)

Đúng trưa có người trút vào một xô. Hãy xét các mực nước trước trưa. Chúng không bao giờ vượt quá mực nước lúc trưa, nên chúng bị chặn trên. Trong tất cả các cận trên có một cận nhỏ nhất, gọi là **cận trên đúng**. Trên tờ giấy này nó là $40$. Bây giờ có người ra sai số $1$. Số $39$ có phải cũng là cận trên không? Không, vì $40$ là số nhỏ nhất rồi. Vậy trước trưa đã có lúc mực nước cao hơn $39$, ở đây là từ mười hai phút trước. Từ lúc ấy nó không thể tụt lại xuống dưới $39$, vì thùng không bao giờ mất nước, và nó cũng không thể vượt $40$. Nó bị giữ trong dải ấy cho đến trưa.

Những lời ấy dùng được cho mọi sai số, mọi thời điểm, trên tờ giấy của mọi cái thùng. Bên trái luôn có giới hạn, đó là cận trên đúng của các mực nước trước đó. Bên phải cũng luôn có, đó là cận dưới đúng của các mực nước sau đó. Đường cong không có cách nào để rung, cũng không có cách nào để bỏ chạy. **Một hàm số chỉ tăng thì có giới hạn từ mỗi bên tại mọi điểm ở bên trong, nên phòng thứ ba đóng cửa với nó.** Phòng thứ nhất cũng đóng. Giá trị nằm giữa hai giới hạn, và nếu hai giới hạn bằng nhau thì giá trị không còn lựa chọn nào. Chỉ còn lại bước nhảy.

Đường cong chỉ đi xuống, như chiều cao cây nến đang cháy, cũng có tính chất này. Cứ lật ngược tờ giấy lại là thấy.

## Bản danh sách các bước nhảy

Nhưng có thể có rất nhiều bước nhảy. Một cái thùng chứa được bao nhiêu? Hai bước nhảy không bao giờ chung nhau một đoạn độ cao nào, vì bước sau bắt đầu ở chỗ ít nhất cũng cao bằng chỗ bước trước kết thúc. Chúng nằm chồng lên nhau như một chồng sách, và chồng sách không cao quá $100$ xen-ti-mét.

![Hình 7. Mỗi bước nhảy của đường cong là một cuốn sách trong chồng bên trái. Các cuốn sách không đè lấn vào nhau.](figs/07-vi.svg)

| Bước nhảy lớn hơn | Nhiều nhất là |
|---:|---:|
| 10 cm | 9 |
| 1 cm | 99 |
| 1/2 cm | 199 |
| 1/1000 cm | 99 999 |

Mười bước nhảy lớn hơn $10$ xen-ti-mét thì cần hơn $100$ xen-ti-mét. Cũng vậy, số bước nhảy lớn hơn $\frac1n$ xen-ti-mét ít hơn $100n$. Với mỗi cỡ, đếm rồi cũng hết.

Như thế không có nghĩa là đếm hết được tất cả các bước nhảy. Oliver chứng minh điều đó bằng một cái xô, có phần hãnh diện. Lúc một giờ, cậu đổ đầy một nửa cái thùng rỗng, $50$ xen-ti-mét trong một lần trút. Lúc một rưỡi, cậu đổ đầy một nửa phần còn lại, $25$ xen-ti-mét. Mười lăm phút sau là $12{,}5$, rồi sau một nửa quãng ấy là $6{,}25$, cứ thế mãi. Giá mà tay cậu nhanh bằng ý định của cậu thì trước hai giờ đã có vô hạn bước nhảy, mà cái thùng vẫn không tràn.

![Hình 8. Ý định của Oliver. Mỗi xô đổ đầy một nửa phần còn trống, và mỗi quãng nghỉ dài bằng nửa quãng trước.](figs/08-vi.svg)

Dù vậy vẫn viết được tất cả các bước nhảy vào một bản danh sách. Trang thứ nhất ghi những bước lớn hơn $1$ xen-ti-mét. Nhiều nhất có $99$ bước, nên trang ấy có lúc xong. Trang thứ hai ghi những bước mới lớn hơn $\frac12$, trang thứ ba ghi những bước lớn hơn $\frac13$, cứ thế tiếp tục. Trang nào cũng xong, và bước nhảy nào cũng tìm được trang của mình. Bước $0{,}3$ xen-ti-mét nằm ở trang thứ tư, vì $0{,}3$ lớn hơn $\frac14$ mà không lớn hơn $\frac13$. Những thứ viết được vào một bản danh sách như vậy gọi là **đếm được**. Vậy đường cong chỉ đi lên thì nhiều nhất cũng chỉ đứt ở một số đếm được các chỗ, còn ở mọi chỗ khác nó liên tục.

Biết điều đó để làm gì? Cước tính theo cân nặng, thuế tính theo thu nhập, số đọc trên nhiệt kế điện tử đều đi lên theo từng bậc. Biết một quy tắc không bao giờ đi xuống là biết trước rằng trong đó không có gì tệ hơn những bậc thang. Người ta có thể ghi các bậc ấy ra, cẩn thận khi tới gần, và yên tâm ở giữa.

## Con đường đã đi

![Hình 9. Trong bảo tàng, gặp một tờ giấy thì hỏi gì.](figs/09-vi.svg)

Chiều tối mưa tạnh, và người ta nghe được cái thùng nghĩ. Nó nghĩ thế này, hoặc gần như thế.

::: {.verse}
**Cái thùng**

| Ta chỉ nhận, không cho,
| Vào rồi thì ở lại.
| Thỉnh thoảng ta nhảy to,
| Lùi thì chưa từng trải.
|
| Các bước nhảy chồng nhau
| Như đĩa xếp trên kệ.
| Cái lớn đếm xong mau,
| Cái bé từ từ kể.
:::

Bây giờ bảo tàng có ba phòng, và ông Gelsoth đã tự tay viết tên lên cửa. Trong phòng thứ ba còn một cái đinh trống. Tờ giấy nào của ông cũng chỉ đứt ở những chỗ lẻ tẻ, giữa chúng là giấy lành, và thỉnh thoảng ông đứng trước cái đinh ấy mà nghĩ. Liệu có đường cong nào đứt ở khắp mọi chỗ không?

## Bí mật toán học

> Cho hàm số $f$ có giá trị ở cả hai bên của $a$, gần $a$ bao nhiêu tùy ý, và viết
>
> $$f(a^-)=\lim_{x\to a^-}f(x)\qquad f(a^+)=\lim_{x\to a^+}f(x)$$
>
> nếu các giới hạn này tồn tại. Điểm $a$ thuộc tập xác định mà tại đó $f$ không liên tục gọi là **điểm gián đoạn**. Đó là
>
> - **gián đoạn bỏ được** nếu $f(a^-)=f(a^+)$ nhưng $f(a)$ là một số khác,
> - **bước nhảy** nếu cả hai giới hạn tồn tại và $f(a^-)\ne f(a^+)$; độ lớn của bước nhảy là $|f(a^+)-f(a^-)|$,
> - **gián đoạn cốt yếu** nếu ít nhất một trong hai giới hạn không tồn tại.
>
> **Hàm số tăng.** Cho $f$ tăng trên một khoảng, tức là $f(x)\le f(y)$ mỗi khi $x<y$. Khi đó tại mọi $a$ của khoảng ấy cả hai giới hạn tồn tại, và
>
> $$f(a^-)=\sup_{x<a}f(x)\le f(a)\le\inf_{x>a}f(x)=f(a^+)$$
>
> Vì vậy mọi điểm gián đoạn của $f$ đều là bước nhảy, và tập các điểm ấy là hữu hạn hoặc đếm được. Hàm số giảm cũng có tính chất đó, với thứ tự đảo lại.

Cách đọc các ký hiệu: $\sup\limits_{x<a}f(x)$ là cận trên đúng của mọi giá trị ở bên trái $a$, còn $\inf\limits_{x>a}f(x)$ là cận dưới đúng của mọi giá trị ở bên phải. Một chỗ mà $f$ không có giá trị nhưng có giới hạn $L$ thì, nói cho chặt chẽ, không phải là điểm gián đoạn. Đó là một chỗ trống của tập xác định, và ta lấp nó bằng $L$ giống như với gián đoạn bỏ được. Ở đây hàm số tăng được phép có những đoạn đi ngang. Nếu các giá trị của $f$ không bị chặn, ta cắt khoảng thành những đoạn $[c_n,d_n]$ lớn dần cho đến khi phủ hết. Trên mỗi đoạn ta đếm như với cái thùng, rồi từ tất cả các danh sách ấy lập được một danh sách.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai câu hỏi | Hỏi bên trái, rồi hỏi bên phải | Xếp loại mọi chỗ đứt |
| Bỏ được | Một giọt mực trên tờ thứ Hai | Biết khi nào chỉ cần một giá trị mới |
| Bước nhảy | Bậc thang giá thuê thuyền | Dè chừng những sai lệch nhỏ ở gần bậc |
| Cốt yếu | Cây bút lông đem rửa | Thôi không cố chữa nữa |
| Hàm số tăng | Cái thùng chỉ có đầy lên | Biết rằng tệ nhất cũng chỉ là bước nhảy |
| Đếm được | Các trang ghi bước nhảy, bước lớn trước | Xếp thứ tự cho vô hạn bước nhảy |

## Thử nghĩ xem

1. Cho $f(x)=\frac x{|x|}$ và $f(0)=0$. Tại $0$ có kiểu đứt nào, và nó lớn bao nhiêu?
2. Cái thùng chỉ đầy lên có thể có chỗ đứt bỏ được không?
3. Mực nước trong cái thùng $100$ xen-ti-mét đã nhảy $30$ lần, lần nào cũng bằng nhau. Mỗi lần nhảy nhiều nhất là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Bên trái $0$ giá trị là $-1$, bên phải là $1$. Cả hai giới hạn tồn tại và khác nhau, nên đó là bước nhảy, độ lớn $2$. Giá trị $0$ ở giữa không chữa được nó. 2. Không. Giá trị nằm giữa giới hạn trái và giới hạn phải. Hai giới hạn ấy bằng nhau thì giá trị cũng bằng chúng. 3. Ba mươi cuốn sách dày bằng nhau trong một chồng cao không quá $100$ xen-ti-mét: $\frac{100}{30}=3\frac13$ xen-ti-mét.
:::

## Ghi chú lịch sử

**Thời đường cong được gọi là liên tục nhờ công thức.** Với Leonhard Euler, năm 1748, một hàm số là liên tục nếu chỉ một biểu thức cho được toàn bộ hàm số ấy. Đường cong ghép từ hai công thức thì không, dù mắt không thấy vết ghép nào. Năm 1844, Augustin-Louis Cauchy đưa ra một ví dụ nhỏ cho thấy cách chia ấy vô nghĩa. Lấy hàm số bằng $x$ khi $x\ge0$ và bằng $-x$ khi $x<0$. Nó có hai công thức. Nhưng nó cũng là $\sqrt{x^2}$, và thế là một công thức. Vậy cùng một đường cong mà vừa liên tục vừa không liên tục. Từ năm 1821 chính Cauchy đã hỏi các giá trị làm gì ở gần một điểm, như ta vừa làm trong bảo tàng, và khi hỏi như thế thì công thức viết ra sao không còn quan trọng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The function concept", MacTutor, University of St Andrews.*
