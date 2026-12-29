---
title: Những chiếc cân biết biến đổi
form: 2
---

Đêm ấy ông Edmund không ngủ được, vì có người đã đem một tờ phiếu của ông trừ đi một tờ khác. Ba giờ sáng, ông mặc nguyên áo ngủ xuống tiệm, thắp nến, rồi xếp phiếu cũ ở bên trái quầy, phiếu đã sửa ở bên phải.

| | Phiếu cũ | | Phiếu đã sửa |
|---|---|---|---|
| 1 | $x+y+z=12$ | 1 | $x+y+z=12$ |
| 2 | $2x+y+z=17$ | 2 | $-y-z=-7$ |
| 3 | $x+2y+3z=23$ | 3 | $z=4$ |

Hôm trước, hai đứa trẻ đã dựa vào phiếu bên phải mà tìm ra khối lượng: gừng $x=5$, tiêu $y=3$, cà phê $z=4$. Chúng còn hỏi lại phiếu cũ, và phiếu cũ cũng gật đầu. Ông Edmund yên lòng được đến khoảng nửa đêm. Rồi ông nghĩ ra một chuyện còn đáng sợ hơn. Nhỡ phiếu cũ có *hai* đáp số, và một cái đã rơi mất dọc đường thì sao? Hoặc nhỡ phiếu đã sửa lại nhận thêm một đáp số mà phiếu cũ không bao giờ chịu thì sao?

Lúc giáo sư và hai đứa trẻ đến ăn sáng, ông vẫn đứng đó, còn ngọn nến đã cháy hết từ bao giờ. Làm sao sửa hết mọi tờ phiếu mà vẫn chắc rằng các đáp số giữ nguyên, không thiếu cái nào và không thừa cái nào?

## Cân cho phép làm gì

Giáo sư chưa trả lời ngay. Ông đặt lên bàn một chiếc cân đang thăng bằng, rồi hỏi mọi người được làm gì với nó mà đòn cân vẫn nằm ngang.

Oliver đề nghị tăng mọi thứ lên gấp ba, cả bên trái lẫn bên phải. Đòn cân vẫn nằm ngang. Alice lấy thêm một chiếc cân khác, cũng đang thăng bằng, rồi trút đĩa trái của nó vào đĩa trái chiếc cân kia, đĩa phải vào đĩa phải. Đòn cân kẽo kẹt một tiếng rồi vẫn nằm ngang, vì hai bên được thêm hai lượng nặng bằng nhau. Ông Edmund chẳng tin ai, nên chỉ cho hai chiếc cân đổi chỗ. Việc ấy cũng được phép.

![Hình 1. Ba việc không làm cân lệch. Những khối xám là phần được thêm vào.](figs/01-vi.svg)

Đó là ba **phép biến đổi hàng**: nhân một hàng với một số, cộng vào một hàng một bội của hàng khác, và đổi chỗ hai hàng. Trừ đi hai lần một hàng cũng là phép thứ hai, với bội là $-2$. Các bước của chàng thám tử hôm trước đều thuộc ba loại này.

Vậy phiếu đúng thì sửa xong vẫn đúng. Bộ số nào khớp mọi phiếu cũ thì cũng khớp mọi phiếu mới, và không có đáp số nào rơi mất dọc đường. Nỗi sợ thứ nhất của ông Edmund tan đi, và ông chịu ngồi xuống ghế. Nỗi sợ thứ hai thì vẫn còn.

## Đường về

Liệu có đáp số nào từ ngoài lọt vào không? Giáo sư cầm mấy tờ phiếu đã sửa và hỏi: từ đây có làm lại được phiếu cũ không? Alice thử. Lúc trước cô đã lấy hàng 2 trừ hai lần hàng 1, nên bây giờ cô cộng vào hàng 2 hai lần hàng 1. Phiếu 2 cũ hiện ra trên quầy, đủ từng con số.

| Phép biến đổi | Ví dụ | Đường về |
|---|---|---|
| Nhân một hàng với $k$, trong đó $k\ne0$ | hàng 2 nhân $3$ | hàng 2 nhân $\tfrac13$ |
| Cộng $k$ lần một hàng khác | hàng 2 trừ $2$ lần hàng 1 | hàng 2 cộng $2$ lần hàng 1 |
| Đổi chỗ hai hàng | hàng 2 và hàng 3 | đổi chỗ thêm lần nữa |

Giờ thì lý lẽ khi nãy chạy được theo chiều ngược lại. Đường về cũng chỉ gồm ba phép ấy, và chúng cũng giữ cho phiếu đúng vẫn đúng. Vậy bộ số nào khớp phiếu đã sửa thì cũng khớp phiếu cũ. Danh sách đáp số bên này nằm trong danh sách bên kia, và ngược lại, nên hai danh sách là một. Hai hệ như thế gọi là **tương đương**.

![Hình 2. Bước nào cũng có đường về. Vì thế phiếu cũ và phiếu mới có cùng các nghiệm.](figs/02-vi.svg)

Ông Edmund ăn một quả trứng. Đó là bữa đầu tiên của ông kể từ khi có phép trừ kia.

## Oliver làm cho phiếu nào cũng đúng

Oliver nghe được nửa đầu câu chuyện, còn nửa sau thì không. Phiếu đúng sửa xong vẫn đúng, cậu nghĩ, vậy tờ phiếu đúng nào ngắn nhất ắt là hay nhất. Trong lúc mọi người ăn sáng, cậu đem nhân tất cả các phiếu với $0$. Rồi cậu đọc to lên, vô cùng đắc ý: $0=0$, $0=0$, $0=0$. Từ xưa đến nay chưa ai viết được những tờ phiếu đúng đến thế.

Sau đó ông Edmund muốn tra xem bao gừng nặng bao nhiêu. Phiếu không phản đối $5$ ki-lô-gam. Phiếu cũng không phản đối $500$ ki-lô-gam. Một bao gừng được phép nặng bằng con cá voi, còn một bao tiêu có nhẹ hơn cả không khí thì cũng chẳng sao.

![Hình 3. Nhân phiếu với 0 thì phiếu vẫn đúng, nhưng không còn đường về. Chẳng ai biết trong đó từng có gì.](figs/03-vi.svg)

Không có điều gì sai cả. Chỉ có điều, từ $0=0$ không còn lối nào quay lại $x+y+z=12$, vì nhân $0$ với số nào thì cũng vẫn là $0$. Đáp số cũ vẫn được nhận, nhưng mọi thứ khác cũng được nhận theo. Vì thế phép thứ nhất phải có điều kiện $k\ne0$.

Cũng vì lẽ ấy mà phép thứ hai nói rõ là hàng *khác*. Lấy một hàng trừ chính nó thì nó cũng thành $0=0$, thế là mất luôn.

::: {.verse}
**Con cá voi trong bao gừng**

| Ba tờ phiếu trên quầy,
| Đọc hoài mà chưa hiểu.
| Oliver nhân không,
| Thế là đúng hết phiếu.
|
| Gừng hỏi: "Tôi nhẹ tênh,
| Như lông gà, được chứ?"
| "Được." "Nặng bằng con voi?"
| "Chẳng thấy ai cấm thử."
|
| Cá voi ngoài khơi xa
| Bơi vào: "Tôi cũng gừng!"
| Tra phiếu, không bằng không,
| Đành gật đầu: "Xin mừng."
:::

## Điểm đứng yên

Xem bằng hình thì dễ hiểu hơn. Có ba ẩn thì khó vẽ, nên Alice lấy lại mảnh giấy trà và quế của buổi sáng đầu tiên: $x+y=10$ và $2x+y=16$. Hai đường thẳng của nó cắt nhau tại $(6;4)$.

Cô lấy hàng 2 trừ hai lần hàng 1, được $-y=-4$, tức là $y=4$. Đó là một đường nằm ngang. Rồi cô lấy hàng 1 trừ hàng 2 mới, được $x=6$, một đường thẳng đứng.

![Hình 4. Các đường thay đổi, nhưng giao điểm vẫn ở trà 6, quế 4.](figs/04-vi.svg)

Mỗi bước chỉ có một đường quay, và nó quay quanh giao điểm, như cánh cửa quay quanh bản lề. Nó không thể làm khác. Giao điểm khớp cả hai hàng cũ, nên cũng khớp mọi hàng được trộn từ hai hàng ấy, mà đường mới chính là một hàng trộn như thế. Cuối cùng còn một đường đứng và một đường ngang, và đáp số đọc được ngay trên hai trục.

## Bảng số gọn gàng

Bước cuối dễ chịu quá, nên Alice muốn làm như vậy cả với ba loại bao. Sau khi khử, các phiếu có dáng cầu thang. Dáng ấy có tên chính thức là **dạng bậc thang**: hàng dưới bắt đầu lùi sang phải so với hàng trên, còn những hàng toàn số $0$ nằm dưới cùng. Số khác $0$ đầu tiên của mỗi hàng là phần tử trụ của hàng ấy.

Giờ cô đi tiếp, từ dưới lên trên. Trước hết cô làm cho mỗi phần tử trụ thành số $1$. Rồi cô dùng chúng để khử các số ở *phía trên*.

![Hình 5. Từ bậc thang đến bậc thang rút gọn. Ở bước cuối, lấy hàng 1 trừ hàng 3, rồi trừ tiếp hàng 2.](figs/05-vi.svg)

Kết quả là **dạng bậc thang rút gọn**: phần tử trụ nào cũng bằng $1$ và là số khác $0$ duy nhất trong cột của mình. Có bảng này rồi thì khỏi cần thế ngược. Nó nói $x=5$, $y=3$, $z=4$, ngoài ra không nói gì thêm.

## Hai lối đi, một bảng số

Oliver muốn chuộc lỗi vụ cá voi, nên giải lại từ đầu, nhưng theo thứ tự của cậu. Cậu đặt phiếu 3 lên trên cùng. Các con số của cậu khác ngay từ bước đầu, đến cuối còn có cả phần ba. Alice chắc chắn cậu tính sai, còn cậu chắc chắn là cô. Hai đứa đem cầu thang ra so, và trừ những số $0$ ra thì chẳng hàng nào giống hàng nào.

![Hình 6. Hai cầu thang dựng từ cùng một bộ phiếu. Bên dưới là dạng rút gọn, đi lối nào cũng tới.](figs/06-vi.svg)

Không ai sai cả. Cầu thang tùy vào lối đi, vì hàng nào đứng đầu là do ta chọn. Nhưng cả hai đứa chỉ dùng những phép được phép, nên hai bảng vẫn có cùng nghiệm với phiếu ban đầu. Mà bảng cuối cùng thì chỉ làm mỗi một việc là đọc tên nghiệm ấy ra. Vì thế nó phải giống nhau.

Điều này đúng cả trong trường hợp chung, kể cả khi hệ có nhiều nghiệm: một ma trận có nhiều dạng bậc thang, nhưng chỉ có một dạng bậc thang rút gọn. Hai người muốn kiểm tra bài của nhau thì điều ấy rất tiện. Nếu hai dạng rút gọn khác nhau, chắc chắn có người tính sai.

## Tờ phiếu không biết gì mới

Dưới chân nến còn một tờ phiếu thứ tư mà chưa ai để ý: $3$ bao gừng, $2$ bao tiêu, $2$ bao cà phê, $29$ ki-lô-gam. Ông Edmund mừng lắm, vì bốn tờ phiếu chắc phải biết nhiều hơn ba tờ. Hai đứa trẻ viết nó xuống dưới ba tờ kia rồi khử lại lần nữa.

Hàng thứ tư thành $0=0$. Lần này chẳng ai nhân với số không. Lý do nằm ngay trong tờ phiếu. Cộng phiếu 1 với phiếu 2, ta được đúng $3x+2y+2z=29$. Nó chỉ nhắc lại điều hai tờ kia đã nói, và phép khử đã phát hiện ra.

![Hình 7. Có bốn phiếu nhưng chỉ có ba phần tử trụ. Phiếu 4 là tổng của phiếu 1 và phiếu 2.](figs/07-vi.svg)

Số phần tử trụ gọi là **hạng**. Hạng cho biết có bao nhiêu tờ phiếu nói thêm được điều mới. Đi lối nào cũng đến cùng một dạng rút gọn, nên hạng không phụ thuộc vào lối đi. Ở đây hạng là $3$, số ẩn cũng là $3$, nên không còn gì để ngỏ. Có thêm phiếu thứ năm, thứ sáu thì chúng cũng chỉ nhắc lại chuyện đã biết, hoặc nói ngược lại. Giả sử lần cân thứ tư chỉ $30$, hàng cuối sẽ là $0=1$, và ít nhất một tờ phiếu đã ghi sai.

| Ta thấy gì trong bậc thang | Điều đó cho biết |
|---|---|
| Hàng có phần tử trụ | Phiếu này nói điều mới |
| Hàng $0=0$ | Phiếu này suy ra được từ các phiếu kia |
| Hàng $0=1$ | Các phiếu mâu thuẫn với nhau |

Vậy các phép biến đổi hàng không chỉ để tìm đáp số. Chúng còn kiểm tra cả chồng phiếu trước khi người ta tin vào đó. Người đo đất làm thế với các số đo của mình, nhà băng làm thế với sổ sách.

## Con đường đã đi

![Hình 8. Đường từ phiếu cũ đến bảng số gọn gàng. Bước nào cũng quay lại được.](figs/08-vi.svg)

::: {.verse}
**Có đi có về**

| Nhân hàng, nhớ tránh số không,
| Nhân không là mất, đừng mong quay về.
| Cộng thêm bội của hàng kề,
| Đem hàng trừ nó, chẳng hề còn chi.
| Đổi hàng thì cứ đổi đi,
| Đổi thêm lần nữa, tức thì như xưa.
| Bước nào cũng có đường đưa
| Về nơi xuất phát, nghiệm chưa đổi gì.
:::

Mười giờ sáng, ông Edmund đóng cửa chớp đi ngủ. Ông đã yên tâm về mấy tờ phiếu, nhưng một ý nghĩ vẫn theo ông lên tận cầu thang. Tờ phiếu thứ tư biến thành $0=0$ mà không hại gì, vì vẫn còn ba tờ phiếu tốt. Nhưng nếu chỉ có hai tờ, mà một tờ chẳng nói được điều gì mới thì sao? Khi ấy còn biết được gì về khối lượng các bao?

## Bí mật toán học

> **Phép biến đổi hàng:** (1) nhân một hàng với một số $k\ne0$; (2) cộng vào một hàng một bội của một hàng *khác*; (3) đổi chỗ hai hàng.
>
> **Định lý.** Mỗi phép biến đổi hàng đều có một phép biến đổi hàng đưa trở lại. Vì vậy các hệ nhận được từ nhau bằng những phép này là **tương đương**: chúng có cùng tập nghiệm.
>
> **Dạng bậc thang:** phần tử trụ của mỗi hàng nằm về bên phải phần tử trụ của hàng trên, các hàng toàn số $0$ nằm dưới cùng. **Rút gọn:** thêm điều kiện mỗi phần tử trụ bằng $1$ và là số khác $0$ duy nhất trong cột của nó. Mỗi ma trận có đúng một dạng bậc thang rút gọn.
>
> **Hạng** $r$ của ma trận: số phần tử trụ. Với các phiếu của ta,
>
> $$\left[\begin{array}{ccc|c}1&1&1&12\\2&1&1&17\\1&2&3&23\end{array}\right]\;\longrightarrow\;\left[\begin{array}{ccc|c}1&0&0&5\\0&1&0&3\\0&0&1&4\end{array}\right],\qquad r=3.$$

Dấu $\ne$ đọc là "khác". Mũi tên đọc là "sau vài phép biến đổi hàng thì thành". Hai bảng không bằng nhau, nhưng có cùng nghiệm. Ở đây ta đếm phần tử trụ của $A$, tức là phần đứng trước vạch ngăn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép biến đổi hàng | Hai chiếc cân thăng bằng gộp lại vẫn thăng bằng | Sửa phiếu mà không làm phiếu sai |
| Đường về | Phiếu cũ bên trái, phiếu mới bên phải, mũi tên đi cả hai chiều | Chắc rằng nghiệm không mất và không thêm |
| Hệ tương đương | Đường quay, giao điểm đứng yên | Giải hệ dễ thay cho hệ khó |
| Bậc thang rút gọn | Hai lối đi, một bảng cuối | Đọc ngay đáp số, so hai bài tính |
| Hạng | Phiếu 4 nhắc lại phiếu 1 và phiếu 2 | Đếm xem mấy phiếu nói điều mới |

## Thử nghĩ xem

1. Một bạn thay hàng 1 bằng hàng 1 cộng hàng 2, rồi thay hàng 2 bằng hàng 2 cộng hàng 1 *mới*. Có quay lại được không, và quay lại thế nào?
2. Phép nào được phép: hàng 2 nhân $-1$, hàng 3 trừ hàng 3, hàng 1 cộng $\tfrac12$ lần hàng 2, hàng 1 nhân $0$?
3. Có ba phiếu $x+2y=5$, $2x+4y=10$ và $3x+6y=15$. Hạng bằng bao nhiêu, và ta biết được gì về $x$ và $y$?

::: {.answers}
**Lời giải.** 1. Được, nhưng phải làm theo thứ tự ngược lại. Trước hết lấy hàng 2 trừ hàng 1 hiện có, rồi lấy hàng 1 trừ hàng 2. 2. Phép thứ nhất và phép thứ ba. Hai phép còn lại biến cả hàng thành số $0$ và không có đường về. 3. Hạng bằng $1$, vì phiếu thứ hai là hai lần phiếu đầu, phiếu thứ ba là ba lần phiếu đầu. Ta chỉ biết $x+2y=5$, mà rất nhiều cặp số khớp với điều đó.
:::

## Ghi chú lịch sử

**Hai người cùng tên Jordan.** Phương pháp đi đến tận dạng rút gọn mang tên Gauss và Jordan. Jordan này không phải nhà toán học nổi tiếng Camille Jordan, mà là nhà trắc địa Wilhelm Jordan. Phương pháp nằm trong cuốn cẩm nang của ông, bản in lần thứ ba, năm 1888. Cùng năm ấy một người tên là Clasen cũng mô tả nó. Năm 1964, A. S. Householder viết rằng gọi tên Jordan là nhầm, vì bản in này được soạn sau khi ông mất. Năm 1987, hai người khác tra lại. Năm 1888 Jordan vẫn sống khỏe, và mầm mống của ý tưởng đã có trong bản in thứ hai năm 1877. Cũng như ông Edmund, họ đã quay về xem phiếu cũ.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)", MacTutor, dẫn theo Althoen và McLaughlin, 1987.*

**Người nắn xương.** Trong nhiều thứ tiếng, môn đại số được gọi bằng một từ gốc Ả Rập, vốn có nghĩa là ghép lại những mảnh đã gãy. Ở Tây Ban Nha ngày trước, *algebrista* là người nắn xương. Trong phần hai của *Don Quixote*, một người như thế đã chăm sóc chàng Samson xấu số. Trên cửa tiệm cắt tóc có khi còn treo biển "Algebrista y Sangrador", nghĩa là nắn xương và trích máu. Các phép biến đổi hàng của chúng ta cũng tháo hệ ra, rồi đường về ghép các mảnh lại như cũ.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (A)", MacTutor.*
