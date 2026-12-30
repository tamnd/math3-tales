---
title: Cuốn sổ của một nghìn bông hoa
form: 2
quote: "Bông hoa trung bình duyên dáng lắm, chỉ tiếc là nàng không có thật."
by: "Alice, trang đầu cuốn sổ"
---

Muốn sang vườn của bà Margaret, phải đi qua một cây cầu gỗ hẹp đến nỗi hai người lịch sự gặp nhau trên cầu thì không ai qua được, vì người nào cũng đứng lại nhường người kia. Bên kia cầu, những lối đi nhỏ cứ quanh co giữa các luống hoa, như thể chúng đã quên mất mình định đi đâu. Mùa xuân, hoa diên vĩ nở kín cả vườn. Ai chịu đứng yên thật lâu sẽ nghe thấy tiếng chúng mở cánh, khẽ như tiếng lật một trang sách.

Diên vĩ là loài hoa vội vàng. Chúng nở vào buổi sáng, và chỉ vài hôm sau đã tàn. Bởi vậy sáng nào cũng thế, trước khi tưới cây, bà Margaret mang một chiếc thước nhỏ và một cuốn sổ ra vườn, cúi xuống từng bông hoa mới nở rồi ghi lại kích thước của nó, cẩn thận như thợ may đo áo cho một vị khách quý. Hoa thì tàn, còn những con số thì không biết tàn. Đến mùa xuân này, trong sổ đã có một nghìn bông.

Oliver mở sổ ra, cứ ngỡ sẽ gặp cả một khu vườn. Cậu chỉ gặp những con số. Chúng đứng thành hàng ngay ngắn từ trang này sang trang khác, như một đội lính đã đứng nghiêm lâu đến mức chẳng còn ai nhớ là để làm gì.

"Cháu tưởng đây là sổ về hoa," cậu nói, giọng hơi thất vọng.

"Đúng là sổ về hoa đấy," bà Margaret đáp. "Chỉ có điều hoa trong này nói bằng tiếng của những con số. Bà già rồi, nghe không kịp nữa. Bà muốn biết những bông nào giống nhau, và chúng có họp thành từng nhóm hay không."

Hỏi những bông hoa thì đã muộn. Phần lớn hoa trong sổ đã rụng cánh từ những mùa xuân trước. Muốn trả lời bà Margaret, chỉ còn cách học thứ tiếng của những con số.

## Bốn số đo của một bông hoa

Mỗi bông diên vĩ có ba lá đài to, thường gọi tắt là đài, xòe ra như ba vạt áo choàng, và ba cánh hoa nhỏ hơn mọc xen ở giữa. Bà Margaret đo chiều dài và chiều rộng của một lá đài, rồi đo chiều dài và chiều rộng của một cánh hoa. Thế là mỗi bông hoa để lại cho đời bốn con số.

![Hình 1. Bốn số đo của một bông diên vĩ. Đây là bông số 3 trong bảng dưới đây.](figs/01-vi.svg)

Alice chép ra năm bông. Mọi số đo đều tính bằng xen-ti-mét.

| Bông hoa | Chiều dài lá đài | Chiều rộng lá đài | Chiều dài cánh | Chiều rộng cánh |
|---|---:|---:|---:|---:|
| 1 | 5,1 | 3,5 | 1,4 | 0,2 |
| 2 | 4,9 | 3,0 | 1,4 | 0,2 |
| 3 | 6,3 | 3,3 | 4,7 | 1,6 |
| 4 | 6,5 | 3,0 | 5,8 | 2,2 |
| 5 | 5,9 | 3,0 | 5,1 | 1,8 |

Rồi cô bé gọt bút chì và gọi từng bông hoa trở lại. Số bảo dài rộng bao nhiêu, cô vẽ đúng bấy nhiêu. Năm bông hoa đã tàn từ lâu lần lượt hiện ra trên giấy, đúng với kích thước ngày chúng nở.

![Hình 2. Một lá đài và một cánh hoa của mỗi bông, vẽ lại từ các số đo theo cùng một tỉ lệ.](figs/02-vi.svg)

Cánh của bông 1 và bông 2 vừa ngắn vừa hẹp, mảnh như vết bút lỡ tay. Cánh của ba bông kia thì dài và rộng, đường hoàng hơn hẳn. Mới có năm bông mà mắt đã thấy hai nhóm. Nhưng cuốn sổ có một nghìn bông, và có lẽ bút chì sẽ hết trước khi hoa hết. Phải tìm cách để những con số tự làm lấy việc này.

## Khu vườn biến thành một ma trận

Bốn số đo của một bông hoa, viết theo đúng thứ tự, tạo thành một vector. Bông thứ nhất là:

$$\mathbf x_1=(5{,}1;\ 3{,}5;\ 1{,}4;\ 0{,}2)$$

Alice xếp năm vector chồng lên nhau, mỗi bông một hàng. Khu vườn, với cả ong bướm và mùi đất ẩm, thu lại thành một bảng số nhỏ nằm gọn trong lòng bàn tay. Mỗi cột trong bảng là một **đặc điểm**, tức là một số đo mà bông nào cũng được đo y như nhau. Bảng số xếp thành hàng và cột như thế là một **ma trận**, còn bảng này là **ma trận dữ liệu**, ký hiệu là $X$.

![Hình 3. Ma trận dữ liệu của năm bông hoa. Đọc theo hàng thì gặp một bông hoa, đọc theo cột thì gặp một đặc điểm.](figs/03-vi.svg)

Đây là một trang sách kỳ quặc, vì đọc ngang hay đọc dọc đều ra chuyện. Đọc ngang hàng 3, ta nghe trọn tiểu sử của bông số 3. Đọc dọc cột 3, ta nghe chuyện về chiều dài cánh hoa, do cả năm bông lần lượt kể.

Tên loài, như setosa hay virginica, thì phải đứng ngoài. Đó là cái nhãn chứ không phải số đo, và chẳng ai biết cộng một setosa với một virginica thì được gì. Bà Margaret ghi tên loài ở bên lề, như người ta giữ tấm thiệp đề tên khách, để sau này kiểm tra xem các con số có tự xếp hoa vào đúng nhóm hay không.

Nếu có $n$ vật và mỗi vật có $d$ đặc điểm, ma trận dữ liệu có $n$ hàng và $d$ cột. Cả cuốn sổ là một ma trận $1000\times4$. Không chỉ hoa mới chịu xếp hàng như vậy:

| Mỗi hàng là | Các cột có thể là |
|---|---|
| Một bông hoa | Chiều dài, chiều rộng của đài và cánh |
| Một hành tinh | Khối lượng, bán kính, nhiệt độ |
| Một bức ảnh | Độ sáng của từng điểm ảnh |
| Một thành phố | Dân số, diện tích, lượng mưa |
| Một bản nhạc | Độ mạnh của từng tần số |

Khi đã đứng vào hàng, hành tinh hay bông hoa thì cũng thế cả. Làm được gì với hoa thì cũng làm được y như thế với hành tinh.

## Giống nhau nghĩa là gần nhau

Alice chọn hai đặc điểm, kẻ hai trục, rồi chấm mỗi bông hoa thành một điểm. Những điểm ấy rơi xuống trang giấy như những con chim đậu xuống cánh đồng: con nào quen nhau thì đậu gần nhau.

![Hình 4. Mỗi bông hoa là một điểm. Hình này chỉ dùng hai trong bốn số đo.](figs/04-vi.svg)

Hai bông hoa có số đo gần bằng nhau thì hai điểm nằm gần nhau. Hai nhóm hiện ra ngay, mỗi nhóm một góc giấy.

Nhưng mỗi bông hoa có tới bốn số đo, nên muốn đặt điểm cho đúng chỗ thì phải có không gian bốn chiều. Không ai vẽ được không gian ấy, kể cả giáo sư Abel, dù ông từng làm hỏng khá nhiều giấy để thử. May thay, ta không cần nhìn thấy một nơi mới đo được khoảng cách trong đó. Trên mặt giấy, việc này có định lý Pythagoras lo: hai hiệu số là hai cạnh góc vuông, khoảng cách là cạnh huyền. Số đo thứ ba đứng vuông góc với cả tờ giấy. Vì thế khoảng cách vừa tìm được và hiệu số thứ ba lại là hai cạnh góc vuông của một tam giác mới, và ta dùng Pythagoras thêm lần nữa. Đến số đo thứ tư cũng làm như vậy. Mỗi lần chỉ cộng thêm một bình phương. Vậy cứ lấy hiệu của từng số đo, bình phương, cộng lại, rồi lấy căn bậc hai. Từ bông 1 đến bông 2:

$$\sqrt{0{,}2^2+0{,}5^2+0^2+0^2}\approx0{,}54$$

Làm như vậy với mọi cặp, ta được bảng khoảng cách giữa năm bông hoa.

![Hình 5. Khoảng cách giữa các bông hoa, tính bằng cả bốn số đo. Ô càng nhạt thì hai bông càng giống nhau.](figs/05-vi.svg)

Những ô nhạt rủ nhau tụ lại thành hai khối: bông 1 với bông 2, và bông 3, 4, 5 với nhau. Đó chính là hai nhóm trong Hình 2. Lần này chẳng ai phải nhìn cánh hoa nào cả. Thật ra những con số cũng gặp may, vì hoa cùng nhóm vốn đã đứng ở những hàng cạnh nhau. Xếp theo thứ tự khác thì khoảng cách vẫn thế, nhưng các ô nhạt sẽ nằm tản mát khắp bảng. Bà Margaret hỏi bằng tiếng của hoa. Giờ câu hỏi ấy đã được dịch sang tiếng của những con số: điểm nào nằm gần điểm nào?

Nhưng ngoài lề ghi ba loài, mà trong bảng chỉ có hai khối. Bông 5 là virginica, vậy mà lại ở gần bông 3, một bông versicolor, hơn là gần bông 4 cùng loài với mình. Khoảng cách biết ai ở gần ai chứ không biết tên ai cả, và với năm bông hoa này, nhìn khoảng cách thì chưa tách được hai loài sau.

## Bông hoa trung bình không tồn tại

Mỗi bông hoa một điểm, nên một nghìn bông là cả một đám mây. Muốn nói đám mây ở đâu, chẳng ai trỏ từng giọt nước, người ta trỏ vào giữa. Alice thử với năm bông của mình. Cô lấy trung bình từng cột và được một bông hoa mới, một bông chưa ai trồng bao giờ:

$$\mathbf m=(5{,}74;\ 3{,}16;\ 3{,}68;\ 1{,}20)$$

Oliver lập luận rất chặt chẽ. Trung bình nghĩa là bình thường. Bình thường nghĩa là ở đâu cũng có. Vậy thì bông hoa trung bình ở đâu cũng có, và ai có thước cũng tìm ra được trước bữa trà. Cậu cầm thước chạy đi.

Cậu quay về khi trà đã nguội, đầu gối lấm đất. Bông nào vừa đài thì lệch cánh. Bông nào vừa cánh thì lệch đài. Cả vườn chỉ có một chú ốc sên chịu nằm yên cho cậu đo. Chú dài đúng $3{,}7$ xen-ti-mét, nhưng chẳng có đài cũng chẳng có cánh. Suốt bữa trà, Alice viết bài thơ này lên mép khăn giấy:

::: {.verse}
**Nàng Trung Bình**

| Có một nàng hoa lạ
| Tên gọi là Trung Bình.
| Ai cũng từng nghe nói,
| Chưa ai gặp bóng hình.
|
| Cậu tìm quanh bờ giậu,
| Cậu hỏi suốt vườn sau.
| Cánh vừa thì đài lệch,
| Có bông nào khớp đâu!
|
| Chỉ thấy chú ốc nhỏ
| Dài đúng cỡ, nằm im.
| Nhưng ốc làm gì có
| Cánh hoa cho cậu tìm.
|
| "Nàng ở đâu, hỡi gió?"
| Gió lượn vòng, khẽ thưa:
| "Ở chỗ mà bên thiếu
| Cân bằng với bên thừa."
:::

Ngọn gió trong bài thơ nói đúng. Hãy tưởng tượng chiều dài cánh hoa được khắc dọc một tấm ván, và mỗi bông hoa là một quả bóng đặt đúng vào vạch của mình. Năm quả bóng nặng như nhau.

![Hình 6. Trung bình là điểm tựa giữ cho tấm ván thăng bằng. Trong năm bông hoa, không bông nào đứng ở đó.](figs/06-vi.svg)

Đó là chỗ duy nhất có thể đặt điểm tựa mà tấm ván không nghiêng. Bên trái là những bông thiếu so với trung bình, bên phải là những bông thừa. Tổng phần thiếu bằng đúng tổng phần thừa. Điểm tựa rơi vào khoảng trống giữa hai nhóm, nơi không có quả bóng nào.

Trọng tâm của một chiếc nhẫn cũng thế: nằm giữa lỗ tròn, nơi không có lấy một chút vàng. Trung bình cho ta biết tâm của đám mây, chứ chẳng hứa ở đó có bông hoa nào. Trung bình còn rất dễ bị lôi kéo. Giả sử bà Margaret quên một dấu phẩy và ghi cánh của bông 5 dài $51$, điểm tựa sẽ chạy theo đúng một quả bóng ấy, và cánh hoa trung bình sẽ dài $12{,}86$ xen-ti-mét, dài hơn mọi cánh hoa thật trong sổ.

## Di chuyển khu vườn về gốc tọa độ

Lá đài của bông số 3 dài $6{,}3$ xen-ti-mét. Như vậy là dài hay ngắn? Con số đứng một mình thì không biết trả lời, cũng như một người sống một mình trên đảo không biết mình cao hay thấp. Phải có ai đó để so. Nàng Trung Bình, tuy không có thật, lại rất hợp với việc này.

Alice lấy từng bông hoa trừ đi trung bình:

$$\mathbf z_i=\mathbf x_i-\mathbf m$$

Chữ $i$ nhỏ là số thứ tự của bông hoa, nên một dòng này nói thay cho cả năm bông. Việc này gọi là **định tâm** dữ liệu. Các hàng mới tạo thành ma trận $Z$. Riêng bông hoa trung bình thì thành $(0;\ 0;\ 0;\ 0)$. Điểm mà mọi số đo đều bằng $0$ gọi là **gốc tọa độ**. Vậy là cả khu vườn đã dời chỗ, và tâm của khu vườn bây giờ nằm ngay ở gốc.

![Hình 7. Ma trận đã định tâm. Màu cho biết mỗi số đo lớn hơn hay nhỏ hơn trung bình, và độ lệch lớn hay nhỏ.](figs/07-vi.svg)

Bây giờ con số nào cũng cho biết mình ở phía nào của trung bình. Lá đài của bông số 3 thưa rằng mình dài hơn trung bình $0{,}56$ xen-ti-mét. Ở cột chiều dài cánh hoa, hai bông đầu xanh như trời vừa tối, ba bông sau ửng màu cam, và hai nhóm lại hiện ra. Mỗi cột có tổng bằng $0$, vì tấm ván vẫn thăng bằng.

Nhưng Oliver thấy lo. Mọi con số đều đã đổi, không còn số nào như cũ. Liệu những bông hoa vốn giống nhau có trở thành xa lạ?

Giáo sư Abel đang đọc báo dưới gốc sồi. Ông không giải thích gì, chỉ đẩy tờ báo từ chỗ nắng sang chỗ râm. Cả trang báo đã sang chỗ khác, vậy mà chữ nào cũng vẫn đứng cạnh những chữ hàng xóm cũ.

![Hình 8. Định tâm đẩy cả đám mây về gốc tọa độ. Hình dạng của đám mây không đổi.](figs/08-vi.svg)

Đám mây cũng thế. Mọi điểm cùng dời đi một đoạn như nhau theo cùng một hướng, nên khoảng cách giữa chúng vẫn giữ nguyên. Khi so sánh hai bông hoa, phần $\mathbf m$ đã trừ ở cả hai lặng lẽ triệt tiêu:

$$(\mathbf x_i-\mathbf m)-(\mathbf x_j-\mathbf m)=\mathbf x_i-\mathbf x_j$$

"Vườn ở đâu thì mặc vườn," giáo sư nói, mắt vẫn không rời tờ báo. "Cái cần biết là hoa khác nhau thế nào." Định tâm xong, ta không còn biết khu vườn ở đâu, chỉ còn biết các bông hoa khác nhau ra sao.

## Đặc điểm nào chênh lệch nhiều nhất?

Nhìn lại Hình 7, cột chiều dài cánh hoa rực rỡ nhất, còn cột chiều rộng lá đài nhợt nhạt như sương. Làm sao nói điều đó bằng một con số? Cộng cả cột thì vô ích, vì tổng lúc nào cũng bằng $0$: phần thừa và phần thiếu bù hết cho nhau. Muốn tránh điều đó, ta bình phương từng độ lệch trước khi cộng. Bình phương rồi thì không còn số nào âm nữa. Cũng có thể chỉ bỏ dấu trừ đi, nhưng bình phương mới là thứ Pythagoras đem cộng, nên dùng bình phương thì độ phân tán của đám mây và khoảng cách trong đám mây được đo theo cùng một cách.

| Bông hoa | Chiều dài cánh | Lệch so với trung bình | Bình phương |
|---|---:|---:|---:|
| 1 | 1,4 | −2,28 | 5,20 |
| 2 | 1,4 | −2,28 | 5,20 |
| 3 | 4,7 | +1,02 | 1,04 |
| 4 | 5,8 | +2,12 | 4,49 |
| 5 | 5,1 | +1,42 | 2,02 |
| **Tổng** | | **0** | **17,95** |

Chia tổng ấy cho $5-1=4$, ta được khoảng $4{,}49$ xen-ti-mét vuông. Đó là **phương sai** của chiều dài cánh hoa. Có năm bông, sao lại chia cho $4$? Năm độ lệch có tổng bằng $0$, nên biết bốn số thì số thứ năm coi như đã định sẵn. Chỉ có bốn số thật sự cho ta biết điều gì mới. Sách toán phổ thông chia cho $5$ và được $3{,}59$; phương sai chia cho $n-1$ như ở đây còn được gọi là phương sai hiệu chỉnh. Căn bậc hai của phương sai, khoảng $2{,}12$ xen-ti-mét, là **độ lệch chuẩn**, cho biết một bông hoa thường đi lạc khỏi trung bình chừng bao xa.

Chiều rộng lá đài có phương sai bé nhất, chỉ $0{,}053$. Oliver thấy thương cột ấy, bèn ghi lại riêng cột ấy bằng mi-li-mét. Thoắt một cái, mọi số trong cột lớn gấp $10$ lần, và phương sai lớn gấp $100$ lần. Đặc điểm khiêm tốn nhất khu vườn phồng lên như con ếch muốn to bằng con bò.

![Hình 9. Phương sai của bốn đặc điểm, mỗi đặc điểm tính bằng bình phương đơn vị của mình. Đổi đơn vị của một cột làm thay đổi thứ tự, dù các bông hoa vẫn như cũ.](figs/09-vi.svg)

Đặc điểm ít chênh lệch nhất bỗng thành đặc điểm chênh lệch nhiều nhất. Vậy mà ngoài vườn, không một bông hoa nào hay biết. Chỉ có chiếc thước đã đổi.

Alice thấy có gì không ổn, bèn tính lại khoảng cách từ bông 1. Hàng thứ ba là cách chữa, lát nữa ta sẽ nói tới.

| Từ bông 1 đến bông | 2 | 3 | 4 | 5 | Gần nhất là |
|---|---:|---:|---:|---:|---|
| Tất cả bằng xen-ti-mét | 0,54 | 3,79 | 5,06 | 4,14 | bông 2 |
| Chiều rộng lá đài bằng mi-li-mét | 5,00 | 4,28 | 7,09 | 6,47 | bông 3 |
| Đã chuẩn hóa | 2,19 | 2,87 | 4,18 | 3,45 | bông 2 |

Ở hàng thứ hai, bông 1 đã bỏ bông 2, người bạn giống mình như đúc bấy lâu, để kết thân với bông 3. Bà Margaret hỏi những bông nào giống nhau, vậy mà câu trả lời lại tùy vào cây bút của một cậu bé thương một cột số.

Cách chữa nằm ở hàng thứ ba. Ta chia mỗi cột cho độ lệch chuẩn của chính cột ấy. Việc này gọi là **chuẩn hóa**. Đơn vị có mặt cả trong số đo lẫn trong độ lệch chuẩn, nên khi chia thì mất đi, và dù đo bằng xen-ti-mét hay mi-li-mét ta cũng được đúng một bảng như nhau. Cột nào có độ lệch chuẩn $2{,}12$ thì chia xong còn $2{,}12/2{,}12=1$, nên mọi cột đều có phương sai bằng $1$, như ở phần cuối của Hình 9.

Nếu một cột tính bằng xen-ti-mét còn cột kia tính bằng gam, ta phải chuẩn hóa trước khi so sánh. Nếu mọi cột cùng một đơn vị thì tùy ta chọn, và chọn chuẩn hóa thì phải trả giá: đặc điểm gần như không chênh lệch cũng được tính ngang với đặc điểm chênh lệch rất nhiều, và hai nhóm hoa không còn cách xa nhau như trước. Bù lại, bông ở gần bông 5 nhất bây giờ là bông 4, cùng loài với bông 5. Cách nhìn nào hay hơn còn tùy ta muốn biết điều gì.

## Con đường đã đi

![Hình 10. Từ cuốn sổ đến câu trả lời. Chỉ khi các cột khác đơn vị mới cần chuẩn hóa.](figs/10-vi.svg)

Alice mới lấy có năm bông, mà sổ của bà Margaret có tới một nghìn. Nhưng những bông còn lại chẳng đòi hỏi gì mới. Một nghìn hàng hay năm hàng thì vẫn từng ấy bước, chỉ có bảng khoảng cách là phình ra tới một triệu ô, và đó là việc của máy tính. Đến truyện 14.6, cả một khu vườn sẽ đi qua con đường này.

Chiều xuống, bà Margaret gấp sổ lại. Bà bảo rằng nếu áp tai vào bìa và biết cách nghe, ta sẽ nghe thấy những con số hát khe khẽ:

::: {.verse}
**Bài hát của cuốn sổ**

| Mỗi hàng kể một bông hoa,
| Cột nào cột nấy đo ra rõ ràng.
| Giống nhau thì ở chung làng,
| Khác nhau thì ở hai đàng cách xa.
| Trung bình có thể vắng hoa,
| Mà hai đầu ván thật thà cân nhau.
| Dời vườn đi tận nơi đâu,
| Gần xa vẫn thế, trước sau một lòng.
| Thước thay, chuẩn hóa cho xong,
| Cột nào cột nấy thôi mong lấn người.
:::

Alice nghe, nhưng mắt vẫn dán vào Hình 4. Những bông có cánh dài thì đài cũng dài, như thể hai đặc điểm ấy đã hẹn nhau từ trước. Hoa có biết hẹn nhau không? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> Cho $n$ vật (trong thống kê gọi là $n$ quan sát), mỗi vật có $d$ đặc điểm (còn gọi là đặc trưng). **Ma trận dữ liệu** $X\in\mathbb R^{n\times d}$ có hàng thứ $i$ là bông hoa $\mathbf x_i^{\mathsf T}$.
>
> **Trung bình:** $\mathbf m=\dfrac1n\displaystyle\sum_{i=1}^n\mathbf x_i$.
>
> **Dữ liệu định tâm** (đưa trung bình về $0$)**:** $Z=X-\mathbf 1\mathbf m^{\mathsf T}$, trong đó $\mathbf 1$ là cột gồm $n$ số $1$. Mỗi cột của $Z$ có tổng bằng $0$.
>
> **Phương sai và độ lệch chuẩn của cột $j$:** $s_j^2=\dfrac1{n-1}\displaystyle\sum_{i=1}^n z_{ij}^2$ và $s_j=\sqrt{s_j^2}$.
>
> **Chuẩn hóa:** thay $z_{ij}$ bằng $z_{ij}/s_j$, khi $s_j\ne0$.

Cách đọc các ký hiệu: $X\in\mathbb R^{n\times d}$ nghĩa là $X$ là một bảng số thực có $n$ hàng và $d$ cột. Dấu $\sum$ nghĩa là "cộng tất cả lại", ở đây với $i=1$, $2$ và cứ thế đến $n$. Số $z_{ij}$ nằm ở hàng $i$, cột $j$ của $Z$. Trong công thức, vector như $\mathbf x_i$ hay $\mathbf m$ đứng thẳng thành cột. Chữ $\mathsf T$ nhỏ đặt cột nằm ngang thành hàng, còn $\mathbf 1\mathbf m^{\mathsf T}$ là bảng gồm hàng $\mathbf m^{\mathsf T}$ viết lại $n$ lần.

Chia cho $n-1$ còn một lý do nữa. Năm bông hoa nói thay cho cả cuốn sổ, nhưng ta không biết trung bình của cả cuốn sổ, đành đo từ trung bình của chính năm bông. Đo từ đó thì tổng các bình phương nhỏ hơn khi đo từ bất kỳ điểm nào khác, nên tổng ấy thường hơi nhỏ. Số chia nhỏ hơn bù lại chỗ thiếu ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận dữ liệu | Hàng là bông hoa, cột là đặc điểm | Ghi lại nhiều vật cùng một cách |
| Khoảng cách | Hai khối ô nhạt | Tìm những vật giống nhau |
| Trung bình | Điểm tựa của tấm ván | Biết đám mây nằm ở đâu |
| Định tâm | Đẩy đám mây về gốc | Chỉ giữ lại sự khác biệt |
| Phương sai | Cột màu đậm hay nhạt | Biết đặc điểm nào chênh lệch nhiều |
| Chuẩn hóa | Bông 2 lại ở gần bông 1 nhất | So sánh các cột khác đơn vị |

## Thử nghĩ xem

1. Bà Margaret phát hiện chiếc thước bị mòn, nên mọi chiều dài cánh hoa đều bị ghi dư $0{,}1$ xen-ti-mét. Hình 7 có thay đổi không?
2. Trong Hình 6, nếu bỏ bông số 4 đi thì điểm tựa phải dời sang bên nào?
3. Một cột có phương sai bằng $0$. Điều đó cho biết gì về những bông hoa? Ta có thể chuẩn hóa cột ấy không?

::: {.answers}
**Lời giải.** 1. Không. Mọi số trong cột dư $0{,}1$ thì trung bình cũng dư $0{,}1$, và hai phần dư triệt tiêu khi ta trừ. 2. Sang trái. Bên phải mất đi một quả bóng, nên điểm tựa phải tiến về phía hai bông cánh ngắn. Trung bình mới là $3{,}15$. 3. Mọi bông hoa có cùng một giá trị ở đặc điểm ấy. Ta không thể chuẩn hóa, vì không chia được cho $0$. Cột ấy cũng không giúp phân biệt các bông hoa, nên có thể bỏ đi.
:::

## Ghi chú lịch sử

**Người phi công trung bình.** Năm 1950, Không quân Mỹ có số đo của 4063 người. Nhiều người nghĩ rằng chỉ cần làm đồ dùng vừa với người trung bình. Gilbert Daniels thử đi tìm người ấy. Ở mỗi số đo, ông chọn một khoảng quanh mức giữa, và ai lọt vào khoảng ấy thì được tính là trung bình. Riêng chiều cao, cứ bốn người thì chừng một người lọt vào. Sau mỗi bước, ông chỉ giữ lại những người vẫn còn trung bình.

| Trung bình ở | Số người còn lại |
|---|---:|
| Chiều cao | 1055 |
| và vòng ngực | 302 |
| và tay | 143 |
| và chân | 73 |
| và lần lượt năm số đo nữa | 28, 12, 6, 3, 2 |
| và số đo thứ mười | 0 |

Giống như Oliver trong khu vườn, Daniels phát hiện ra rằng trung bình có thể là một nơi không có ai cả.

*Nguồn: G. S. Daniels, "The 'Average Man'?", báo cáo kỹ thuật, Wright Air Development Center, tháng 12 năm 1952.*

**Những bông hoa này có thật.** Năm hàng trong sổ của bà Margaret lấy từ một bảng nổi tiếng gồm 150 bông diên vĩ thuộc ba loài: setosa, versicolor và virginica. Nhà thực vật học Edgar Anderson thu thập số liệu, và R. A. Fisher in bảng ấy vào năm 1936. Từ đó, rất nhiều người học thống kê và học máy đã bắt đầu với chính những bông hoa này. Ta sẽ gặp cả khu vườn ở truyện 14.6.

*Nguồn: tài liệu của phần mềm R, "Edgar Anderson's Iris Data"; UCI Machine Learning Repository, "Iris".*
