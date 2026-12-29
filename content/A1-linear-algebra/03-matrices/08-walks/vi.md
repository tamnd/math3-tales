---
title: Có bao nhiêu đường đến lâu đài?
---

::: sofar
**Chuyện đã qua.** Hôm nay là thứ Bảy, và đến trưa thì cây cầu kéo của lâu đài phải nằm xuống. Hai đứa trẻ đã biết hai cỗ máy bị mất nằm ở chỗ nào. Các dụng cụ nằm trong hộp xì gà, còn danh sách một trăm cặp quả nặng thì bà Delia đã có từ nửa đêm. Chỉ còn thiếu một thứ, đó là chuyến đi. Bảy giờ, xe ngựa của thư viện rời quảng trường. Người đánh xe là Jonas. Con ngựa của chú ăn một túi yến mạch cho mỗi chặng đường, và chưa bao giờ chú đi hai lần cùng một lối.
:::

Bảy giờ, cỗ xe đứng ở quảng trường. Bảy giờ mười, nó vẫn đứng đó.

Xe sơn vàng, mui phủ vải dầu đen. Trên ghế xà ích có một người râu rậm, mặc áo khoác xanh, bên cạnh là ba túi yến mạch. Con ngựa nhìn mấy cái túi. Người đánh xe nhìn con đường vào rừng. Rồi chú nhìn con đường ra cối xay.

"Chú Jonas ơi?" Alice nói. "Bảy giờ mười rồi ạ."

"Chú đứng đây từ năm giờ," Jonas nói. "Chú đang tìm lối thứ ba."

Chú là người ít lời, nên mãi hai đứa mới hỏi ra được đầu đuôi. Thư viện mỗi năm cho mượn sách một ngày, vậy mỗi năm chú đến lâu đài một lần. Đây là lần thứ năm. Hai năm đầu chú mang theo hai túi, hai năm sau chú mang ba. Cứ hết một chặng thì con ngựa ăn một túi. Không có túi là nó không đi tiếp, mà mang túi thừa về cũng không được, vì khi ấy nó biết là vẫn còn.

"Thế sao chú không đi lại lối cũ ạ?" Oliver hỏi.

Jonas nghĩ một lúc. "Thì lối ấy chú *đi rồi* còn gì," chú nói.

Bác Thomas đã vẽ cho chú một tấm bản đồ ở mặt sau phong bì. Trên đó có bốn địa điểm là quảng trường, khu rừng, cối xay và lâu đài, với năm con đường nối chúng.

![Hình 1. Thứ Bảy, bảy giờ mười. Con ngựa đã sẵn sàng.](figs/1-square.svg)

"Ba túi là ba chặng," Oliver nói. "Từ quảng trường đến lâu đài. Chắc chẳng có mấy cách." Cậu bấm đốt ngón tay. Tay trái để đếm địa điểm, tay phải để đếm chặng, và cậu ra ba. Cậu đếm lại, ra một. Lần thứ ba cậu đếm thành tiếng, và ra bốn.

"Lần nào cũng ra một số khác," cậu nói, "mà lần nào anh cũng thấy chắc chắn."

Bây giờ đến lượt bạn. A là quảng trường, B là khu rừng, C là cối xay và D là lâu đài. Đường nào cũng đi được cả hai chiều, và được phép quay đầu đi ngược lại. Có bao nhiêu cách đi từ A đến D bằng đúng ba chặng? Bạn thử đi đã, rồi hãy đọc tiếp.

![Hình 2. Phong bì của bác Thomas. Bốn địa điểm và năm con đường.](figs/2-map.svg)

## Nơi áp chót

Alice không đếm gì cả. Cô nhìn tòa lâu đài.

"Khi chỉ còn *một* túi thì mình đang ở đâu nhỉ?" cô hỏi.

"Làm sao anh biết được," Oliver nói. "Ở đâu chẳng được."

"Không phải ở đâu cũng được. Lâu đài chỉ có hai con đường. Vậy đến túi cuối cùng thì mình đang ở trong rừng, hoặc đang ở cối xay. Hết, không còn chỗ nào nữa." Cô giơ hai ngón tay lên, và cô không cần đến ngón thứ ba. "Thế thì em đâu phải tìm đường đến lâu đài. Em chỉ cần biết có mấy cách đến khu rừng bằng hai túi, và mấy cách đến cối xay bằng hai túi. Rồi em cộng lại."

"Em chỉ đẩy câu hỏi ra xa thôi."

"Vâng," Alice nói. "Đẩy đến khi nào nó bé thì thôi."

Đến khu rừng bằng hai túi thì phải đi qua một nơi có đường vào rừng, và nơi đó chỉ có thể là cối xay. Một cách. Đến cối xay bằng hai túi thì đi qua rừng. Một cách.

"Một với một," Oliver nói. "Hai. A, B, C, D và A, C, B, D."

Jonas gật đầu. "Rừng, cối xay, lâu đài," chú nói. "Đấy là năm ngoái. Cối xay, rừng, lâu đài. Đấy là năm kia."

Vậy là lối thứ ba không có, mà chú tìm nó từ lúc năm giờ. Con ngựa đổi chân đứng.

## Trên cánh cửa xe

Cỗ xe chưa được rửa từ mùa hè năm ngoái. Oliver đặt ngón tay lên cánh cửa và viết vào lớp bụi.

Giữa hai nơi mà có đường thì cậu viết số một, không có đường thì viết số không. Quảng trường có đường vào rừng và ra cối xay, nên hàng của quảng trường là 0 1 1 0. Nơi nào cậu cũng viết một hàng như thế.

$$M=\begin{pmatrix}0&1&1&0\\1&0&1&1\\1&1&0&1\\0&1&1&0\end{pmatrix}$$

"Bản đồ đấy," cậu nói. "Chỉ thiếu mấy cái cây. Giờ thì đến nơi áp chót của em, nhưng làm cho mọi chỗ. Không chỉ cho lâu đài." Cậu bắt đầu với những nơi mà từ quảng trường đi một túi là đến: 0 1 1 0. Với hai túi thì được 2 1 1 2. Số hai ở đầu là đi vào rừng rồi quay về, và ra cối xay rồi quay về. Với ba túi thì được 2 5 5 2.

![Hình 3. Xuất phát từ quảng trường. Mỗi con số là tổng các con số ở bước trước, tại những nơi có đường nối đến.](figs/3-rows.svg)

"Không được thừa túi nào," Alice nói chậm rãi. "Nhưng nếu thừa một túi thì sao nhỉ?"

Oliver nhìn hàng cuối cùng. Cậu nhìn cột của lâu đài. Cột ấy ghi không, một, một, không, vì từ quảng trường hay từ chính lâu đài thì không đến đó được, chỉ từ rừng và từ cối xay mới được.

"Hai nhân không," cậu nói. "Thêm năm nhân một. Thêm năm nhân một. Thêm hai nhân không. Là mười." Ngón tay cậu dừng lại trên cánh cửa. "Alice. Đây là một hàng, còn đây là một cột."

"Ơ," Alice nói.

"Từ hôm thứ Ba đến giờ mình có làm gì khác đâu! Máy này trước, rồi máy kia sau. Hôm đó mình đi từ mũi tên sang mũi tên, và phép tính cũng y như thế này. Bảng này nhân với chính nó là ra mọi cách đi bằng hai túi. Nhân thêm lần nữa là ra mọi cách đi bằng ba túi."

Cậu viết tiếp cho đến khi chạm vào bánh xe.

$$M^2=\begin{pmatrix}2&1&1&2\\1&3&2&1\\1&2&3&1\\2&1&1&2\end{pmatrix}\qquad M^3=\begin{pmatrix}2&5&5&2\\5&4&5&5\\5&5&4&5\\2&5&5&2\end{pmatrix}$$

"Hàng của quảng trường, cột của lâu đài, số hai của mình kia rồi," Alice nói. "Còn số năm này là từ rừng ra cối xay, mà có ai hỏi đâu."

"Trong này có hết," Oliver nói. "Kể cả những chỗ chẳng ai muốn đi."

Jonas đã trèo xuống khỏi ghế. Chú đọc cánh cửa xe của mình từ trái sang phải. "Mười," chú nói. "Nếu có bốn túi."

"Mười ạ," Oliver nói.

"Nhưng chú có ba. Tám giờ ông Edmund mới mở cửa hàng."

Lúc ấy là bảy giờ hai mươi. Bỗng có người hắng giọng phía sau. Giáo sư Abel ra vẫy tay tiễn họ, và ông đang đi dép trong nhà. "Không biết con ngựa nghĩ sao về yến mạch nấu cháo nhỉ?" ông hỏi.

Ông về nhà và quay lại với một cái túi giấy. Đó là bữa sáng của ông, cho khoảng một tuần.

## Cái hộp bỏ quên

Jonas không nói chú sẽ chọn lối nào trong mười lối. Chú đặt túi thứ tư cạnh ba túi kia. Chú nhìn con ngựa, con ngựa nhìn chú, và ai cũng thấy là nó bắt đầu sinh ý. Rồi họ đi vào rừng.

Rừng tối và xanh. Con ngựa được ăn túi thứ nhất. Oliver thò tay xuống dưới ghế, rồi cậu thò tay xuống dưới cái ghế kia.

"Cái hộp," cậu nói.

Nó nằm trên thành đài phun nước. Cậu đã đặt nó ở đó vì cậu cần một ngón tay để viết lên bụi.

"Phải quay lại thôi!" Alice kêu lên. "Chú Jonas ơi! Bọn cháu bỏ quên cây cầu ở quảng trường rồi!"

"Thì đang quay lại đây," Jonas nói.

Chú đã cho xe quay đầu từ lúc nào. "Rừng, quảng trường, cối xay, lâu đài," chú nói. "Lối này chú chưa đi bao giờ."

Ở quảng trường, giáo sư ngồi trên thành đài phun nước. Lúc này ông đã đi giày. Ông ôm hộp xì gà trên đầu gối, và trên hộp xì gà là Euclid. "Trong mười cách thì có bốn cách đi qua đây lần nữa," ông nói. "Nên ông nghĩ cứ đợi một lát đã, rồi hẵng chạy theo."

Ông trèo lên xe. Một cái hộp và một con mèo thì vẫn đặt vừa trên đầu gối.

::: {.play #oat-walks}
![](figs/play-still.svg)

**Mấy túi yến mạch của Jonas.** Bạn là người đánh xe, và bạn xuất phát từ quảng trường. Hãy bấm vào một nơi có đường nối với chỗ bạn đang đứng. Mỗi chặng tốn một túi, và khi hết túi cuối cùng thì bạn phải có mặt ở nơi mà đề bài yêu cầu. Hãy tìm mọi cách đi, mỗi cách một lần. Khi nào bạn cho là đã hết thì bấm nút. Hàng số ở dưới cùng có thể giúp bạn. Nó cho biết có mấy cách đi đến từng nơi khi chỉ còn một túi. Có một đề bài mà không có cách đi nào cả.
:::

## Giữa trưa

Lối ngắn nhất đến lâu đài dài bảy cây số. Họ đi hết mười ba, và lúc mười giờ mười lăm thì con ngựa được ăn yến mạch nấu cháo bên bờ hào.

Cây cầu đứng ở bờ bên kia và chỉ thẳng lên trời. Cạnh nó, trên tường thành, có một bà cụ nhỏ bé mặc áo khoác xanh lá, một ngón tay đeo cái đê khâu. Vắt ngang hào là một sợi dây phơi có treo cái giỏ. Thư của bà ra ngoài bằng cách ấy, và xúp của bác Thomas cũng thế.

"Đứa nào là đứa dùng máy ép?" bà Delia gọi sang.

Oliver giơ tay.

"Cháu viết thư khá lắm," bà Delia nói, và bà kéo sợi dây.

Cái giỏ chở hộp xì gà sang bên kia. Họ nghe tiếng bà trên cầu thang, rồi tiếng bà giữa đám bánh răng, rồi một lúc lâu không nghe gì cả. Alice lẩm nhẩm "ở giữa C và H". Giáo sư nhìn đồng hồ, còn Euclid nhìn mặt nước.

Đúng trưa, đồng hồ trên tháp điểm chuông, và sau bức tường có cái gì kêu đánh *cách*.

Cây cầu nghiêng đi. Nó nghiêng ra tận ngoài hào, ván cầu xô lệch cả, như một cỗ bài bị ai đẩy. Nó nghiêng lần thứ hai, và đầu cầu hạ xuống ngang mặt đường. Trông nó vẹo vọ. Nó nghiêng lần thứ ba. Đầu cầu không nhúc nhích, chỉ có các tấm ván tự kéo mình cho thẳng, kêu đánh rắc. Nó nằm đó, dài bốn mét, và nó chưa hề xoay một lần nào.

"Giờ đến máy kéo dài," Oliver thì thầm.

Cây cầu tự trượt ra khỏi mình, lớp đồng này chui ra từ lớp đồng kia, cho đến khi nó chạm vào bờ đá trước mặt con ngựa. Tám mét. Phía sau, hai quả nặng được kéo lên, hai rưỡi bên trái và hai bên phải.

![Hình 4. Giữa trưa. Ba lần trượt và một lần kéo dài, lần lượt từng việc một.](figs/4-bridge.svg)

Jonas cầm lấy dây cương. "Đoạn này thì năm nào cũng như năm nào," chú nói, và chú chẳng vui vẻ gì về chuyện ấy. Họ đi qua, và cây cầu không bập bênh.

## Bí mật toán học

Một tấm bản đồ gồm các địa điểm và các con đường gọi là một **đồ thị**. **Ma trận kề** $M$ của nó có một hàng và một cột cho mỗi địa điểm. Ở hàng $i$, cột $j$ là số 1 nếu có đường đi từ $i$ đến $j$, và là số 0 nếu không có.

Một **hành trình** là một chuyến đi qua các con đường, hết đường này đến đường khác. Nó được phép trở lại một nơi đã qua, và được phép dùng một con đường hai lần. Jonas cần mọi hành trình có đúng $n$ chặng, và tất cả đều nằm trong một cái bảng:

$$(M^n)_{ij}=\text{số hành trình gồm }n\text{ chặng từ }i\text{ đến }j$$

Vì sao một phép nhân lại đếm được? Hãy lấy hai chặng từ $i$ đến $j$. Ở giữa là một địa điểm $k$ nào đó. Nếu cả hai con đường đều có thì $M_{ik}M_{kj}=1\cdot1=1$, còn nếu thiếu một đường thì tích ấy bằng 0. Bây giờ hãy cộng lại cho mọi địa điểm ở giữa:

$$(M^2)_{ij}=\sum_kM_{ik}M_{kj}$$

Đó chính là hàng nhân cột. Với hành trình dài hơn thì ta cứ lặp lại câu hỏi của Alice. Hành trình nào gồm $n+1$ chặng cũng đi qua một nơi áp chót $k$. Đến đó thì có $(M^n)_{ik}$ cách, rồi $M_{kj}$ cho biết có đường cho chặng cuối hay không. Trong phép nhân ma trận, ta nhân dọc theo một lối đi và cộng các lối đi lại với nhau.

![Hình 5. Mười hành trình bốn chặng từ A đến D. Năm hành trình có nơi áp chót là khu rừng, năm hành trình là cối xay.](figs/5-ten.svg)

Không ai phải liệt kê các hành trình, và đó là cái hay của nó. Với sáu túi thì đã có 58 hành trình. Với một nghìn địa điểm thay vì bốn, quy tắc vẫn thế, chỉ có cái bảng to hơn. Mạng đường sắt hay các trang web nối với nhau bằng liên kết cũng là những tấm bản đồ như vậy.

## Thử tại nhà: thành phố của riêng bạn

Vẽ năm địa điểm lên giấy: cái giường của bạn, nhà bếp, cửa ra vào, hàng bánh, và một nơi bạn muốn đến. Nối vài nơi trong số đó với nhau. Rồi viết ra cái bảng gồm số không và số một.

Bây giờ đặt ngón tay lên cái giường, và nhờ ai đó nói bạn được đi mấy bước, chẳng hạn ba. Cuối cùng bạn có thể ở đâu, và bằng mấy cách? Hãy viết cạnh mỗi nơi một con số. Bắt đầu với số 1 ở cái giường và số không ở mọi chỗ khác. Cứ mỗi bước, mỗi nơi nhận tổng các con số của những nơi nối với nó. Sau ba bước, hãy lấy ngón tay kiểm tra lại hai con số. Nếu ngón tay và cái bảng không khớp nhau thì có lẽ lỗi tại ngón tay.

## Câu đố

1. Trong $M^2$, hàng của khu rừng và cột của khu rừng gặp nhau ở số 3. Đó là ba hành trình nào? Đường chéo của $M^2$ nói cho bạn biết điều gì về một địa điểm?
2. Có bao nhiêu hành trình bốn chặng từ quảng trường đến *khu rừng?* Bạn chỉ cần một hàng của $M^3$.
3. Một cái cây đổ, và con đường giữa khu rừng và cối xay chỉ còn đi được theo chiều từ rừng ra cối xay. Con số nào trong $M$ thay đổi? Bây giờ Jonas có bao nhiêu cách đi ba chặng từ quảng trường đến lâu đài?

::: answers
**1.** Đi rồi quay về: BAB, BCB và BDB. Trên đường chéo của $M^2$ là số con đường ở mỗi địa điểm, vì đường nào cũng có thể đi ra rồi quay về. **2.** Nơi áp chót trước khu rừng là quảng trường, cối xay hoặc lâu đài. Hàng của quảng trường trong $M^3$ là 2 5 5 2, vậy có $2+5+2=9$. **3.** Ở hàng của cối xay, cột của khu rừng, số 1 biến thành số 0, và cái bảng không còn là ảnh trong gương của chính nó nữa. Chỉ còn lại ABCD, vậy có một cách.
:::

## Chỗ câu chuyện nói chưa thật

Có ba chỗ. Thứ nhất, một hành trình không phải lúc nào cũng là một lối đi khôn ngoan. Trong mười hành trình có bốn hành trình đến lâu đài, quay đầu ngay trước cổng rồi lại trở lại. Nếu không nơi nào được đi qua hai lần thì chẳng có cách nào đi bốn chặng cả. Đếm riêng những lối đi như thế khó hơn nhiều, và lũy thừa của một cái bảng không làm được. Thứ hai, Jonas chỉ cần một hàng của cái bảng, mà Oliver viết kín cả cánh cửa. Nếu bạn chỉ muốn biết các cách đi từ quảng trường thì mỗi túi chỉ cần một hàng là đủ, như trong Hình 3. Thứ ba, ngựa thật không đếm túi. Nó sinh ý vì mùi chuồng, mà mùi ấy thì từ cối xay đã ngửi thấy rồi.

## Trên bến tàu

Thư viện của lâu đài là một căn phòng dài, và mỗi bạn đọc được mượn một cuốn sách. Oliver đọc các gáy sách từ đầu này đến đầu kia. Cậu chọn một cuốn mỏng màu xám, vì cái tên của nó: *Những điều luật của một thế giới*.

Bà Delia đóng dấu vào sách. "Một tuần nữa phải trả," bà nói.

"Nhưng một năm nữa xe mới lại đến cơ mà!"

"Ngày nào bác Thomas chẳng đến," bà Delia nói. "Bác ấy có cái túi."

Rồi bà trả lại hộp xì gà cho họ. Trong hộp có ba dụng cụ và một củ hành. Mùa thu người ta sẽ tháo nước hào, bà nói, và khi ấy bà sẽ tự đi lấy hai cỗ máy lên.

::: verse
| Muốn hay mấy lối lâu đài,
| hỏi nơi áp chót: rừng ngoài, cối trong.
| Lùi thêm chặng nữa là xong,
| cộng hai ngả lại, ngựa mong lên đường.
:::

Ngựa về nhà thì chẳng cần yến mạch. Lượt về, nó tự chọn đường, còn Jonas thì nhìn sang phía khác. Oliver mở cuốn sách ra. Cậu cứ mong trong đó có một tấm bản đồ.

"Không có bản đồ," cậu nói. "Đến một *địa điểm* cũng không có."

## Hai tấm thẻ trong ngăn kéo của giáo sư

*Điều gì viết trên thẻ đều có thật. Còn lại là truyện.*

::: card
**Từ này ở đâu ra? · Người đưa thư Trung Hoa**

Năm 1960, Mei-Ko Kwan 26 tuổi, là giảng viên trẻ ở Đại học Sư phạm Sơn Đông, Trung Quốc. Ông công bố một bài báo về một người đưa thư. Người đưa thư phải đi qua mọi con phố trong khu của mình rồi quay về bưu điện. Đi thế nào thì ngắn nhất? Bài báo viết bằng tiếng Trung, và hai năm sau nó được dịch sang tiếng Anh. Jack Edmonds đọc được và đem bài toán ấy ra ngoài Trung Quốc. Theo các tác giả của nguồn dưới đây, ông cũng là người đầu tiên gọi nó là bài toán người đưa thư Trung Hoa. Cái tên ấy không nói về người đưa thư. Nó được đặt để vinh danh Kwan.

*Nguồn: M. Grötschel và Y. Yuan, "Euler, Mei-Ko Kwan, Königsberg, and a Chinese Postman", Documenta Mathematica, Extra Volume ISMP (2012), tr. 43 đến 50.*
:::

::: card
**Chưa ai biết · Lối đi không bao giờ quay lại**

Hãy đi trên giấy kẻ ô từ góc này sang góc khác, và đừng bao giờ giẫm lên một góc hai lần. Với một bước thì có 4 cách, rồi 12, 36, 100, 284, 780. Về lâu dài, cứ thêm một bước thì con số ấy lại nhân lên khoảng 2,638 lần. Nhưng chưa ai biết chính xác con số này. Trong tập bài giảng năm 2012, bốn nhà toán học viết rằng người ta mới chỉ chứng minh được nó nằm giữa 2,62 và 2,68. Còn trên giấy kẻ ô sáu cạnh, như tổ ong, thì người ta đã biết. Ở đó Hugo Duminil-Copin và Stanislav Smirnov chứng minh được nó bằng $\sqrt{2+\sqrt2}$.

*Nguồn: R. Bauerschmidt, H. Duminil-Copin, J. Goodman và G. Slade, "Lectures on Self-Avoiding Walks", arXiv 1206.2092; H. Duminil-Copin và S. Smirnov, arXiv 1007.0575; OEIS, A001411.*
:::

::: links
**Truyện sau:** 4.1, *Những điều luật của một thế giới*. Mười câu, và chẳng câu nào nói về cái gì cả.

**Quay lại:** 3.2, *Hai cỗ máy không chịu đổi chỗ*. Ở đó hàng nhân cột nghĩa là máy này trước, máy kia sau.

**Bưu thiếp từ ga D3** (Lý thuyết đồ thị): *"Oliver thân mến, ở đây chỉ có chấm và vạch, thế mà vẫn chẳng ai tìm được lối ra. Cánh cửa của cháu đã đến nơi. Chúng tôi không rửa nó đâu. Edmund & Sons, chi nhánh Mạng Lưới Đường."*

**Bưu thiếp từ ga S21** (Phép đếm và xác suất): *"Alice thân mến, chúng tôi cũng đếm bằng ngón tay, nhưng chúng tôi đeo găng nên không ai thấy. Hãy luôn hỏi xem ai đến sau cùng. Edmund & Sons, chi nhánh Vũ Hội Hóa Trang."*

**Trong Math3 Handbook:** A1, mục 3.8, định nghĩa `def:adjacency-matrix`, định lý `thm:walks`, ví dụ `ex:graph-walks`, và chỗ dễ sai `pit:walk-not-path`.
:::
