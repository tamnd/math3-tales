---
title: Nhà vua không ngủ được
form: 2
quote: "Tìm điểm lạc: không dài, không rộng, không có đặc điểm gì khác."
by: "Giáo sư Abel, giấy dán cửa bếp"
---

Mười một giờ đêm, nhà vua khoác áo ngủ xuống bếp, vì ngài cứ nghĩ mãi về mấy sợi dây. Cô bé Alice và cậu bé Oliver đã ở đó rồi. Giáo sư Abel thì tháo tung cái kẹp gắp đường ra để tìm cái điểm bị thiếu.

"Ta muốn tự tay làm lại hết một lượt," nhà vua nói, "cả chuyện cắt lẫn chuyện đi." Bác đầu bếp đã đi ngủ, bánh thì bác khóa trong tủ. Nhưng bác để lại một ngọn nến, một quả trứng, ít dây và một tấm khăn, thế là đủ cho ba thí nghiệm. Trang này kể lại các thí nghiệm ấy để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: quả trứng và ngọn nến

Bạn chỉ cần những thứ có trong bếp: một mẩu nến ngắn, một quả trứng đặt trong cốc đựng trứng, một ấm trà và một cái thước. Mẩu nến đứng trên bàn, cách tường $90$ cm, ngọn lửa cao $3$ cm so với mặt bàn. Quả trứng cùng với cốc cao $9$ cm. Đặt trứng vào giữa nến và tường. Bóng của trứng trên tường cao hơn chính quả trứng.

Nếu trứng cách ngọn lửa $10$ cm thì bóng cao $57$ cm. Nếu cách $60$ cm thì bóng cao $12$ cm. Ấm trà cao $21$ cm. Có chỗ nào đặt trứng để bóng cao đúng bằng ấm trà không? Khi trứng dịch chuyển, chiều cao của bóng thay đổi liên tục, mà $21$ nằm giữa $12$ và $57$. Vậy chỗ ấy có thật, theo định lý giá trị trung gian, cái định lý về ấm nước. Nhưng chỗ ấy ở đâu?

Ta thử chỗ chính giữa. Nếu ở đó bóng cao quá thì phải đưa trứng ra xa ngọn lửa, còn nếu thấp quá thì đưa lại gần. Đằng nào thì cũng bớt được một nửa quãng, khỏi phải tìm ở đó nữa. Sau đó lại thử chỗ chính giữa của nửa còn lại.

| Lần thử | Chỗ cần tìm nằm giữa | Đặt trứng ở | Bóng cao | Kết luận |
|---:|---|---:|---:|---|
| 1 | $10$ và $60$ | $35$ | $18{,}4$ | thấp quá, lại gần |
| 2 | $10$ và $35$ | $22{,}5$ | $27$ | cao quá, ra xa |
| 3 | $22{,}5$ và $35$ | $28{,}75$ | $21{,}8$ | cao quá, ra xa |
| 4 | $28{,}75$ và $35$ | $31{,}9$ | $19{,}9$ | thấp quá, lại gần |
| 5 | $28{,}75$ và $31{,}9$ | $30{,}3$ | $20{,}8$ | thấp quá, lại gần |

(Các số này là số tính ra rồi làm tròn. Ngọn lửa ở nhà bạn chập chờn, nên số đo của bạn sẽ hơi khác.)

![Hình 1. Quãng còn phải tìm ở mỗi lần thử. Chấm tròn là chỗ chính giữa sắp được thử, đường thẳng đứng là chỗ đúng.](figs/01-vi.svg)

Sau chín lần thử, đoạn còn lại dài $50:2^9$ cm, chưa đến một milimét. Bạn không cần công thức nào cả, chỉ cần hai điều: đại lượng thay đổi liên tục, và một đầu thì cao quá, đầu kia thì thấp quá. Thiếu điều thứ nhất là hỏng. Cái đèn có công tắc thì hoặc tối hoặc sáng, chia đôi bao nhiêu lần cũng không tìm ra vị trí nào của công tắc để đèn sáng một nửa.

Bây giờ đến lượt bạn, với chiếc bình của nhà vua, cao $33$ cm. Bình đặt ở phòng bên, và trên tường có một vạch chấm đánh dấu chiều cao của bình. Gian bếp thì tối. Trứng đặt được ở $501$ chỗ, từ $10{,}0$ cm đến $60{,}0$ cm, cứ cách $0{,}1$ cm lại có một chỗ. Bạn đặt trứng vào một chỗ rồi thắp nến, lúc ấy mới thấy bóng. *Hãy tìm chỗ mà bóng trứng cao đúng bằng chiếc bình. Bạn phải thắp nến mấy lần?* Trước hết, hãy đoán xem bao nhiêu lần thì chắc chắn đủ.

::: {.play #egg-shadow}
![Hình 2. Ngọn nến, bức tường và chiếc bình ở phía sau tường. Quả trứng được vẽ ở hai chỗ để so sánh: càng gần ngọn lửa thì bóng càng cao.](figs/02-vi.svg)

Trên giấy: ánh sáng đi thẳng. Từ ngọn lửa đến đỉnh quả trứng, tia sáng lên cao thêm $9-3=6$ cm trên quãng $d$, vậy đến tường thì tia sáng lên cao thêm $6\cdot90:d$ cm. Bóng cao $3+540:d$ cm. Hãy chia đôi đoạn từ $10$ đến $60$ cho đến khi đoạn còn lại ngắn hơn một xentimét, rồi tính ra chỗ chính xác.
:::

### Thí nghiệm thứ hai: hai ngón tay

Bạn cần một sợi dây, chính sợi dây ấy buộc lại thành vòng, và một tấm khăn trải bàn. Alice đặt một ngón tay vào đầu dây bên trái, Oliver đặt một ngón vào đầu bên phải. Mỗi người phải đi sang đầu bên kia mà không rời khỏi dây. Đi nhanh hay chậm, dừng lại hay quay lui đều được. Hai ngón tay có thể không lần nào chạm nhau không?

Bạn hãy thử rồi hãy đọc tiếp. Trên sợi dây thì lần nào hai ngón cũng gặp nhau. Lúc đầu Alice ở bên trái Oliver, lúc cuối cô ở bên phải. Ta cắm cho mỗi thời điểm một lá cờ: đỏ nếu lúc ấy cô ở bên trái cậu, xanh nếu cô ở bên phải. Nếu hai ngón không bao giờ gặp nhau thì thời điểm nào cũng có cờ, và trong một quãng ngắn trước và sau thời điểm ấy, màu cờ vẫn thế. Nhưng thời gian từ đầu đến cuối liền một mảnh, nên chỉ có một màu. Mà cờ lúc đầu màu đỏ, cờ lúc cuối lại màu xanh. Vô lý.

Trên cái vòng, hai ngón tay bắt đầu ở hai chỗ đối diện nhau và phải đổi chỗ cho nhau. Bây giờ thì dễ: cả hai cùng đi theo chiều kim đồng hồ, chẳng ngón nào đuổi kịp ngón nào. Trên tấm khăn, một người chỉ cần tránh sang bên một chút. Thế là chỉ bằng hai ngón tay, ta sờ ra được sợi dây khác cái vòng và tấm khăn.

![Hình 3. Hai ngón tay đổi chỗ trên sợi dây, trên cái vòng và trên tấm khăn. Chỉ trên sợi dây hai ngón mới buộc phải gặp nhau.](figs/03-vi.svg)

Nhà vua thấy ngay chuyện này dùng được. Tháp của ngài có một con dốc không bậc thang, uốn vòng lên đến độ cao $24$ m. Hôm thứ hai, từ tám đến chín giờ, bác quản gia bưng bánh lên tháp. Hôm thứ ba, cũng từ tám đến chín giờ, bác bưng chiếc đĩa không đi xuống. Có lúc nào mà đúng giờ ấy hôm trước và hôm sau bác ở cùng một độ cao không?

| Lúc | Độ cao hôm thứ hai (m) | Độ cao hôm thứ ba (m) | Hôm thứ hai trừ hôm thứ ba |
|---|---:|---:|---:|
| 8 giờ | $0$ | $24$ | $-24$ |
| 8 giờ 15 | $8$ | $22$ | $-14$ |
| 8 giờ 30 | $8$ | $12$ | $-4$ |
| 8 giờ 45 | $18$ | $9$ | $9$ |
| 9 giờ | $24$ | $0$ | $24$ |

Ta vẽ hai hôm lên cùng một trang giấy. Thế là có hai bác quản gia trên cùng một con dốc, một bác đi lên, một bác đi xuống, và hai bác phải gặp nhau. Hiệu ở cột cuối đi từ số âm sang số dương, mà cả hai độ cao đều thay đổi liên tục, nên ở giữa có lúc hiệu bằng $0$. (Nếu là cầu thang thì phải cẩn thận, vì số bậc nhảy từ số này sang số kia.) Bảng còn cho biết lúc ấy nằm giữa hai mốc giờ nào. Nếu từ 8 giờ 30 đến 8 giờ 45 bác đi đều thì lúc ấy là khoảng 8 giờ 35, ở độ cao khoảng $11$ m. Bác đi nhanh hay chậm không quan trọng. Hôm thứ hai bác có ngồi nghỉ và ăn vụng dọc đường thì chuyện ấy vẫn xảy ra.

![Hình 4. Hôm thứ hai và hôm thứ ba của bác quản gia trên cùng một trang giấy. Hai đường cắt nhau giữa 8 giờ 30 và 8 giờ 45.](figs/04-vi.svg)

### Thí nghiệm thứ ba: người xây cầu

Bạn cần tám đồng xu, một ít que diêm và một tờ giấy. Đồng xu là đảo, và trên biển giữa các đảo có mười hai chỗ xây được cầu. Ba cây cầu đã có sẵn: $AB$, $BC$ và $CD$. Vậy đất liền đang gồm năm mảnh.

*Điều ước thứ nhất: nối tất cả thành một mảnh, với ít cầu nhất.* Ba cây đã có cũng tính vào. Hãy đoán con số trước khi bắt đầu, rồi thử làm với ít hơn một cây.

*Điều ước thứ hai: bão có cuốn mất một cây cầu bất kỳ thì đất vẫn liền một mảnh.* Ở đây ta gọi một cây cầu là **cầu yếu** nếu mất cầu ấy thì có một mảnh bị tách làm hai. Vậy không được có cây cầu yếu nào. Cần bao nhiêu cầu?

::: {.play #bridge-builder}
![Hình 5. Tám hòn đảo. Ba cây cầu đã xây, chín chỗ còn lại vẽ bằng nét chấm. Cầu yếu màu cam, và lúc này cả ba cây đều yếu. Trong trò chơi, cầu không yếu có màu xanh.](figs/05-vi.svg)

Trên giấy: đặt cho mỗi cây cầu một que diêm, và sau mỗi que hãy đếm số mảnh đất. Rồi nhấc thử từng que ra xem số mảnh có tăng không. Mười hai chỗ ấy là $AB$, $AG$, $AH$, $BC$, $BG$, $CD$, $CF$, $CG$, $DE$, $DF$, $EF$ và $GH$. Đáp án ở cuối phần câu đố.
:::

Với điều ước thứ hai, Oliver nghĩ đến một cái vòng, tám đảo và tám cầu. Ý ấy hay, và cũng đáng tìm hiểu vì sao vùng biển này không cho phép.

## Câu đố

1. Không gian chỉ có một điểm có liên thông không?
2. Hai đường tròn chạm nhau tại đúng một điểm. Hình ấy có liền một mảnh không? Cái kẹp gắp đường phải gắp điểm nào thì hình rời ra làm hai?
3. Một không gian liên thông có thể có một tập con không liên thông không?
4. Một ánh xạ liên tục đi từ đường tròn đến một không gian mà trong đó tập nào cũng mở. Ánh xạ ấy có thể nhận bao nhiêu giá trị khác nhau?
5. Một cây đàn ống chỉ có ba thanh kéo. Thanh thứ nhất chỉ kéo được trong $2$ đoạn rời nhau, thanh thứ hai trong $3$ đoạn rời nhau, còn thanh thứ ba kéo đến đâu cũng được trên một đoạn liền. Tập các thế đàn gồm mấy mảnh?
6. Một xứ có ba chỗ, và các tập mở là $\varnothing$, $\{1\}$, $\{1,2\}$ và $\{1,2,3\}$. Xứ này có liên thông không? Có đi được từ $3$ đến $1$ không?
7. Trong một không gian, mỗi thành phần liên thông chỉ là một điểm. Oliver bảo rằng vậy thì mỗi điểm là một tập mở. Cậu nói có đúng không?
8. Tập $A$ liên thông. **Bao đóng** của $A$ gồm $A$ và mọi chỗ mà lân cận nào cũng có người của $A$. **Phần trong** của $A$ gồm những chỗ có cả một lân cận nằm trọn trong $A$. Bao đóng có chắc chắn liên thông không? Còn phần trong thì sao? (Hãy nghĩ đến hai hình tròn chạm nhau.)
9. Giá trị của $x^5+x-1$ là khoảng $-0{,}0127$ tại $x=0{,}75$ và khoảng $0{,}0136$ tại $x=0{,}76$. Vì sao phương trình $x^5+x-1=0$ có một nghiệm nằm giữa hai số ấy? Phải chia đôi mấy lần thì biết được nghiệm với sai số không quá $0{,}001$?

::: {.answers}
**Lời giải.**

1. Có. Phép tách cần hai phần, phần nào cũng phải có người, mà một điểm thì không đủ cho cả hai.
2. Có. Mỗi đường tròn đều liên thông, và điểm chung truyền màu cờ từ bên này sang bên kia. Phải gắp đúng điểm chung ấy: thiếu điểm ấy thì còn lại hai đường tròn, mỗi đường mất một điểm. Gắp điểm nào khác thì phần còn lại vẫn dính với nhau.
3. Có. Đường thẳng liên thông, mà tập con gồm hai điểm $0$ và $1$ thì có hai mảnh.
4. Một. Ảnh của một không gian liên thông thì liên thông, mà trong không gian như thế, ngoài tập rỗng chỉ có các tập một điểm là liên thông.
5. Có $2\cdot3\cdot1=6$ mảnh. Cứ chọn cho mỗi thanh một đoạn thì các thế đàn tương ứng là tích của những không gian liên thông, nên liên thông. Hai cách chọn khác nhau thì tách được ra, chỉ cần nhìn vào một thanh kéo.
6. Liên thông, vì tập mở nào không rỗng cũng chứa $1$, nên hai tập như thế bao giờ cũng có chỗ chung. Đi được: lúc $0$ thì ở chỗ $3$, mọi lúc sau đó thì ở chỗ $1$. Tập mở nào chứa $3$ cũng chứa tất cả.
7. Không đúng. Đám bụi từ dải ruy băng của nhà vua có các thành phần đều là một điểm, thế mà ngay sát mỗi hạt vẫn có hạt khác, gần tùy ý.
8. Bao đóng thì liên thông, vì mỗi chỗ thêm vào có một lân cận cùng màu cờ với mình, trong đó có người của $A$, nên chỗ ấy mang màu cờ của $A$. Phần trong thì chưa chắc. Hai hình tròn đặc chạm nhau tại một điểm hợp lại thành một tập liên thông. Phần trong của tập ấy là hai hình tròn mở, không có điểm chạm, tức là hai mảnh.
9. Hàm số liên tục và đổi dấu, nên có chỗ bằng $0$ ở giữa. Đoạn ấy dài $0{,}01$. Chia đôi $3$ lần thì còn $0{,}00125$, chia $4$ lần thì còn $0{,}000625$. Vậy bốn lần là đủ.

*Chiếc bình.* Chỗ cần tìm cách ngọn lửa $540:30=18$ cm. Có $501$ chỗ đặt trứng. Nhìn chỗ chính giữa một lần thì còn nhiều nhất $250$ chỗ, lần sau còn $125$, rồi $62$, $31$, $15$, $7$, $3$ và $1$. Lần thứ chín là nhìn vào chỗ cuối cùng ấy. Vậy thắp nến chín lần thì lúc nào cũng đủ.

*Các cây cầu.* Điều ước thứ nhất cần $7$ cầu. Khi chưa có cầu nào thì có tám mảnh, mà mỗi cây cầu bớt được nhiều nhất một mảnh. Ai chỉ xây cầu giữa hai mảnh khác nhau thì sau bảy cây sẽ còn một mảnh, và có nhiều cách làm như thế. Khi ấy cả bảy cây đều yếu. Điều ước thứ hai cần $9$ cầu. Đảo nào cũng phải có ít nhất hai cầu, vì nếu chỉ có một thì cây ấy yếu. Vậy phải có ít nhất $8$ cầu, và nếu chỉ có $8$ thì mỗi đảo có đúng hai cầu. Khi ấy hãy đi từ $A$, và rời mỗi đảo bằng cây cầu mà bạn chưa đi lúc đến. Sẽ có lúc bạn đến một đảo lần thứ hai, và đảo ấy chỉ có thể là $A$, vì ở các đảo kia cả hai cầu đã dùng hết. Vậy đường đi là một cái vòng, không còn cầu nào từ vòng đi ra ngoài, mà đất lại liền một mảnh, nên cả tám đảo nằm trên vòng. Nhưng các đảo $D$, $E$, $F$ chỉ nối được với những đảo khác qua $C$, mà một cái vòng chỉ đi qua $C$ một lần. Vậy phải có chín cầu, và hai cái vòng cùng đi qua $C$ thì làm được: $AB$, $BC$, $CG$, $GH$, $AH$ và $CD$, $DE$, $EF$, $CF$. Ở đó mất cây cầu nào cũng không sao. Mất đảo $C$ thì khác: $C$ mà chìm xuống nước thì đất rời làm hai mảnh.
:::

## Sổ tay của cả chương

Một giờ rưỡi sáng, nhà vua đọc, Alice chép, còn Oliver cầm ngọn nến, lúc này đã ngắn lắm rồi.

| Câu chuyện | Câu hỏi | Điều tìm ra | Dùng để làm gì | Cẩn thận |
|---|---|---|---|---|
| Những tấm bản đồ nhàu | Có cắt đất làm hai được không? | Liên thông: không chia được đất thành hai phần đều mở, đều có người và không chung ai. Mọi lá cờ cùng màu | Từ "quanh đây giống nhau" suy ra "đâu cũng giống nhau", và tìm nghiệm của phương trình | Danh sách tập mở quyết định, không phải hình vẽ |
| Cây đàn ống | Có cắt tập các thế đàn được không? | Tích của các không gian liên thông thì liên thông | Một chứng minh cho mọi thanh kéo, kể cả khi có vô hạn thanh | Với tô pô hộp thì sai |
| Quần đảo | Có mấy mảnh? | Thành phần liên thông, tức những phần liên thông lớn nhất | Đếm số mảnh của mạng lưới và của hình ảnh | Mỗi mảnh là một điểm không có nghĩa là các điểm đứng riêng rẽ |
| Con đường rung | Có đi đến đó được không? | Liên thông đường thì liên thông | Cách dễ nhất để chứng tỏ "liền một mảnh" | Chiều ngược lại thì không đúng |
| Cô bọ chét | Nhìn thật gần thì sao? | Liên thông địa phương. Nếu quanh mỗi chỗ đều đi lại được thì liên thông kéo theo liên thông đường | Phần mở của mặt phẳng: liền một mảnh thì đi lại được | Cả xứ không cho biết gì về chỗ nhỏ |
| Hộp chữ cái bị uốn cong | Có phải cùng một không gian không? | Bỏ vài điểm đi rồi đếm số mảnh | Đường thẳng khác mặt phẳng | Số bằng nhau chưa chứng minh được "là một" |

![Hình 6. Điều nào kéo theo điều nào. Mũi tên nét liền thì lúc nào cũng đúng. Mũi tên nét chấm cần thêm điều kiện ghi bên cạnh.](figs/06-vi.svg)

::: {.verse}
**Đêm trong bếp**

| Nhà vua cắt chỉ, cắt vòng,
| Nến tàn thấp xuống, trong lòng chưa yên.
| Vật gì giữ được vẹn nguyên
| Là nhờ đâu vậy? Nói liền cho ta.
| Một là dao khắp gần xa
| Không nơi cắt được, ấy là liền nhau.
| Hai là dù đứng nơi đâu
| Cũng tìm ra lối, trước sau tới nhà.
| Có đường, dao cắt chẳng ra,
| Liền nhau, chưa chắc đã qua tới bờ.
:::

Rồi ngọn nến tắt. Trong bóng tối nghe tiếng cái kẹp gắp đường lách cách, và tiếng giáo sư bảo rằng ông đã tìm ra cái điểm ấy, hoặc ít ra cũng tìm ra một điểm.

## Cánh cửa tiếp theo

Sáng hôm sau, ông cụ Bernard, thủ thư của xứ Topolia, đến nhờ giúp. Ông mang theo một chiếc chìa khóa to đến nỗi Oliver tưởng là chìa khóa của cả thị trấn. Nhà vua muốn đi du lịch, và ngài muốn mang theo cả vương quốc trong một chiếc vali, vì ngài không chịu được cảnh thiếu thứ gì.

Ông Bernard chỉ cho họ xem hai sợi dây trên bàn. Sợi nào cũng dài một mét. Sợi thứ nhất có cả hai đầu mút. Sợi thứ hai thiếu hai đầu mút, chỉ thiếu hai điểm cuối cùng thôi, mắt thường không thấy khác gì. Ông bảo sợi thứ nhất thì xếp vào vali được. Với sợi thứ hai, ông đã thử suốt đêm, mà lúc nào cũng có thứ gì đó tuột ra ở mép.

![Hình 7. Hai sợi dây dài bằng nhau. Sợi thứ nhất có hai đầu mút, sợi thứ hai thì không.](figs/07-vi.svg)

Cả hai sợi đều liền một mảnh, sợi nào cũng đi lại được, và sợi nào cũng có vô số điểm. Cái kẹp thì phân biệt được hai sợi, vì chỉ sợi thứ nhất có những chỗ gắp đi mà vẫn còn một mảnh. Nhưng vì sao sợi này xếp được còn sợi kia thì không, chẳng có gì trong chương này giải thích được. Làm sao một chiếc vali kích thước hữu hạn lại chứa được một thế giới có vô số điểm?
