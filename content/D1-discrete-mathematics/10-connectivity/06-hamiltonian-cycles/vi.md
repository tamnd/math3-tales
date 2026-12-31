---
title: Hai mươi đảo, không đảo nào hai lần
form: 2
quote: "Tôi không bao giờ đến một chỗ hai lần. Vì thế tôi rất khó tìm lại cái ô."
by: "Một người khách ăn tối"
---

Trên bàn có hai mươi tấm thiệp, và tấm nào cũng viết: *Mời các bạn đến ăn tối. Xin đừng đến hai lần.*

Câu thứ hai là phép lịch sự ở Quần đảo. Khách mà quay lại thì tức là lần đầu chưa được ăn no. Bởi vậy hai mươi hòn đảo đã bàn nhau làm một bữa tối hai mươi món, mỗi đảo một món. Món xúp và chỗ treo áo khoác ở đảo A, và cuối buổi bốn người khách phải trở lại đó để lấy áo. Ở giữa, mỗi đảo còn lại phải ghé đúng một lần. Thứ tự thì khách tự chọn.

![Hình 1. Hai mươi hòn đảo mang chữ từ A đến T. Ba mươi cây cầu là các đường kẻ, và mỗi đảo có ba cây.](figs/01-vi.svg)

## Quy tắc của hôm qua

"Không được đâu," Oliver nói, khi chưa ai kịp mặc áo khoác. Trong đầu cậu còn nguyên quy tắc của truyện trước, và cậu đã đếm xong: đảo nào cũng có ba cây cầu. Hai mươi đảo, đảo nào cũng lẻ, mà số nơi lẻ thì không được quá hai. Cậu đã đi tìm giấy để viết thư xin lỗi chủ nhà.

Alice ngăn cậu lại. Quy tắc ấy đúng, nhưng nó trả lời một câu hỏi khác.

| | Chuyến kiểm tra | Bữa tối |
|---|---|---|
| Phải dùng đúng một lần | mỗi cây cầu | mỗi hòn đảo |
| Có thể bỏ qua | không bỏ gì cả, dù chỉ một cây cầu | cầu, bao nhiêu cây cũng được |
| Có thể lặp lại | đảo | không gì cả, trừ nơi bắt đầu cũng là nơi kết thúc |

Một vòng qua hai mươi đảo thì có hai mươi cây cầu. Mười cây còn lại chẳng ai cần đến. Đến mỗi đảo, ta vào bằng một cây cầu và ra bằng cây thứ hai, còn cây thứ ba cứ nằm đó mà nghỉ. Số ba có lẻ cũng chẳng phiền ai.

Vậy ở đây số cầu chẵn hay lẻ không cho biết gì. Hãy xem bốn bản đồ nhỏ. Ở hai bản đồ, mọi số đều chẵn, nên có một chuyến đi qua mọi cây cầu rồi về nhà. Ở hai bản đồ kia thì không. Và trong mỗi cặp, một bản đồ có vòng qua mọi đảo, mỗi đảo một lần, còn một bản đồ thì không.

![Hình 2. Bốn bản đồ nhỏ. Dòng trên: có thể qua mỗi cây cầu một lần rồi về nhà không. Dòng dưới: có thể ghé mỗi đảo một lần rồi về nhà không.](figs/02-vi.svg)

| Bản đồ | Số cầu ở các đảo | Mỗi cây cầu một lần rồi về | Mỗi đảo một lần rồi về |
|---|---|---|---|
| vòng bốn đảo | 2, 2, 2, 2 | có | có |
| chiếc nơ | 2, 2, 4, 2, 2 | có | **không**, phải qua đảo giữa hai lần |
| hình vuông có hai đường chéo | 3, 3, 3, 3 | **không** | có, đi theo bốn cạnh |
| ngôi sao | 1, 1, 1, 3 | không | không |

Một vòng qua mọi đảo, mỗi đảo đúng một lần, rồi về nơi bắt đầu gọi là **chu trình Hamilton**. Trong truyện này, "vòng qua mọi đảo" luôn có nghĩa như vậy. Nếu ghé mỗi nơi đúng một lần mà không về nhà, đó là **đường đi Hamilton**.

## Đủ hai mươi món mà không có áo khoác

Alice đặt ngón tay lên đảo A, như hôm trước cô đã làm trên cát. Ngón tay đi theo vành ngoài qua B, C, D và E, rồi theo vành kế tiếp, N, O, F, G, H, I, J, K, L, M, và cuối cùng vào trong, S, R, Q, P, T. Hai mươi đảo, không đảo nào hai lần!

Nhưng T nằm ở trong cùng, và ba cây cầu của đảo ấy dẫn đến O, P và S. Áo khoác thì treo ở A. Đây là một đường đi Hamilton chứ chưa phải chu trình, và cứ thế thì cuối buổi bốn người sẽ về nhà mà không có áo.

![Hình 3. Hai lần thử. Bên trái: đủ hai mươi đảo, nhưng không có cầu từ T về A. Bên phải: một vòng qua mọi đảo, kết thúc ở A.](figs/03-vi.svg)

Sai ở đâu? Đó mới là chỗ khó chịu. Không bước nào trông có vẻ sai. Ở truyện trước, ta cứ đi mà không cần nghĩ, và chỉ mắc kẹt ở đúng nơi cần đến. Ở đây, một ngã rẽ lúc đầu có thể làm hỏng đoạn cuối, mà phải đến cuối ta mới biết.

Alice đành lùi lại từng bước và thử những ngã rẽ khác, cho đến khi cô tìm ra:

*A, B, C, D, E, N, M, L, K, J, I, H, G, P, Q, R, S, T, O, F, A.*

**Ai nói "có" thì chỉ cần đưa ra một vòng qua mọi đảo.** Người khác kiểm tra trong hai phút là xong. Ta đọc hai mươi chữ cái, xem có thiếu chữ nào hay chữ nào lặp lại không, rồi tìm từng cây trong hai mươi cây cầu trên bản đồ.

## Tìm thì mất bao lâu?

Có một ngón tay và một chút may mắn thì hết mười phút. Oliver muốn biết nếu không may, và cứ thử hết mọi cách, thì sao.

Từ A có ba cách đi. Ở mỗi đảo sau đó, ta đã đến bằng một cây cầu, nên chỉ còn nhiều nhất hai cây để chọn. Cả thảy có mười chín bước, một bước có ba cách chọn và mười tám bước có hai cách. Vậy có nhiều nhất $3\cdot2^{18}=786\,432$ lối đi. Nhiều lối dừng sớm hơn, vì sẽ gặp lại một đảo, nhưng phải thử mới biết. Với một cái máy thì chừng ấy chẳng đáng kể. Nhưng rồi thêm mười đảo nữa:

| Số đảo, mỗi đảo ba cây cầu | Số lối phải thử, nhiều nhất là |
|---:|---:|
| 20 | 786 432 |
| 30 | 805 306 368 |
| 40 | 824 633 720 832 |
| 100 | một số có 30 chữ số |

Thêm mười đảo là thêm mười lần chọn một trong hai, nên số lối tăng gấp $2^{10}=1024$ lần. Có những cách tìm khôn hơn, bỏ qua được rất nhiều lối. Nhưng một cách tìm nhanh trên *mọi* bản đồ, nhanh như việc đếm các nơi lẻ ở truyện trước, thì chưa ai biết. Và cũng chưa ai chứng minh rằng không có cách như thế. Điều này ta đành tin những người chuyên nghiên cứu các cách tìm như thế.

![Hình 4. Cứ thêm mười đảo thì việc tìm kiếm lâu hơn khoảng một nghìn lần. Các cột trông chỉ dài thêm một ít, vì mỗi nấc sang phải là gấp 1000 lần.](figs/04-vi.svg)

## Muốn nói "không" thì làm thế nào

Khi mọi người đang ăn cá ở đảo K, một cậu bé mang đến thêm một tấm thiệp. Ở vịnh bên cạnh có ba túp lều đánh cá đứng giữa nước và hai bến. Mỗi lều có một cây cầu sang mỗi bến, ngoài ra không có cây nào khác. Người ở đó muốn mời một bữa sáng năm món, ăn xong về lại nơi bắt đầu, không nơi nào hai lần.

Lần này Alice có thể nói "không", mà không phải thử hết mọi thứ tự. Trong đầu, cô bỏ hai bến đi. Còn lại gì? Ba túp lều, mỗi lều trơ trọi giữa nước, tức là ba mảnh.

Còn nếu bỏ đi hai nơi trong một vòng thì vòng ấy còn lại gì? Một vòng bị khuyết hai chỗ thì rời ra thành nhiều nhất hai mảnh, và mỗi mảnh vẫn dính liền nhờ các cây cầu của nó. Nhưng không cây cầu nào nối hai túp lều, nên mỗi mảnh chứa nhiều nhất một lều. Hai mảnh thì hai lều: lều thứ ba sẽ không có khách.

![Hình 5. Bên trái: hai bến và ba túp lều. Ở giữa: bỏ hai bến thì còn ba mảnh. Bên phải: một vòng bỏ đi hai nơi thì chỉ còn hai mảnh.](figs/05-vi.svg)

**Nếu bỏ đi một số nơi mà số mảnh còn lại nhiều hơn số nơi đã bỏ, thì không có vòng nào qua mọi nơi, mỗi nơi một lần.** Chiếc nơ trong bảng cũng là một trường hợp như thế: bỏ một đảo ở giữa thì còn hai mảnh.

Đó là một lý do tốt để nói "không", nhưng không phải lúc nào cũng có. Có một bản đồ nổi tiếng mang tên Julius Petersen: năm đảo ở ngoài thành một vòng, năm đảo ở trong nối với nhau như ngôi sao năm cánh, và mỗi đảo ngoài có một cây cầu sang đảo trong ở cạnh nó. Ở đó, dù ta bỏ những nơi nào, số mảnh còn lại cũng không bao giờ nhiều hơn số nơi đã bỏ. Vậy mà thử hết mọi lối thì vẫn không có vòng nào qua mọi đảo. Cho nên phép thử không thấy gì thì ta cũng chưa biết gì.

## Khi nào có thể hứa trước là "có"

Lúc ăn phó mát ở đảo R, bà chủ nhà hỏi các đảo nên xây cầu thế nào để khách luôn tìm được một vòng qua mọi đảo, dù bản đồ ra sao. Giáo sư Abel đặt nĩa xuống, vì câu này thì có lời đáp. **Nếu có $n$ hòn đảo, từ ba trở lên, và đảo nào cũng có cầu đến ít nhất $n/2$ đảo khác, thì luôn có một vòng qua mọi đảo, mỗi đảo một lần.** Chẳng hạn sáu đảo, mỗi đảo ba cây cầu.

Lý do của câu này dài nhất chương. Hôm nay ai muốn tin lời giáo sư thì cứ đọc tiếp từ chỗ bánh ngọt ở đảo F.

Muốn hiểu vì sao, ta trải một sợi dây lên bản đồ, theo các cây cầu từ đảo này sang đảo khác, không qua đảo nào hai lần. Sợi dây phải dài hết mức có thể. Trên sáu hòn đảo trong hình, dây đi qua 1, 2, 3, 4, 5 và 6.

Hãy nhìn đầu dây bên trái. Mọi cây cầu từ đó đều dẫn đến những đảo nằm trên dây. Nếu có một cây dẫn đi chỗ khác thì ta đã nối dây dài thêm được. Đầu bên phải cũng vậy. Bây giờ ta đặt dấu vào các khoảng giữa hai đảo cạnh nhau trên dây:

| Đầu dây | Có cầu đến | Đặt dấu | Các khoảng có dấu |
|---|---|---|---|
| đầu trái, 1 | 2, 4, 5 | ngay trước đảo ấy | 1-2, 3-4, 4-5 |
| đầu phải, 6 | 5, 3, 2 | ngay sau đảo ấy | 5-6, 3-4, 2-3 |

Có sáu dấu, mà dây chỉ có năm khoảng. Vậy phải có một khoảng mang hai dấu, ở đây là khoảng giữa 3 và 4. Một đầu dây không bao giờ đánh dấu một khoảng hai lần, vì các cây cầu của nó dẫn đến những đảo khác nhau. Vậy một dấu là của đầu trái, một dấu là của đầu phải. Như thế nghĩa là có cầu từ 1 đến 4, và có cầu từ 6 đến 3. Ta cắt dây ở khoảng ấy rồi trải lại: từ 1 đến 3 như cũ, từ 3 sang 6, từ 6 lùi về 4, và từ 4 về nhà ở 1.

![Hình 6. Bên trên: sợi dây và các dấu. Khoảng giữa 3 và 4 có hai dấu. Các dấu ở 1-2 và 5-6 là do những cây cầu nằm ngay trên dây. Bên dưới: cắt dây ở đó, và dây thành một vòng.](figs/06-vi.svg)

Với $n$ hòn đảo cũng làm như thế. Mỗi đầu dây cho ít nhất $n/2$ dấu, cả hai đầu cho ít nhất $n$ dấu. Dây đi qua nhiều nhất $n$ đảo, nên có nhiều nhất $n-1$ khoảng. Phải có một khoảng mang hai dấu, và dây thành một vòng.

Có thể còn đảo nào nằm ngoài vòng không? Với nhiều cầu như vậy, cả bản đồ liền một mảnh, như ta đã thấy ở truyện 10.2. Vậy phải có một cây cầu dẫn từ vòng ra một đảo ở ngoài. Ta mở vòng ở đúng chỗ ấy và nối thêm đảo mới, thế là có một sợi dây dài hơn sợi dài nhất. Điều đó không thể xảy ra. Vậy vòng đi qua mọi đảo.

Lời hứa này đòi hỏi rất nhiều: có hai mươi đảo thì mỗi đảo phải có mười cây cầu. Các đảo của buổi tối nay chỉ có ba cây mỗi đảo, vậy mà vẫn có một vòng qua mọi đảo. **Điều kiện ấy đủ, nhưng không cần.** Thiếu nó thì ta lại phải đi tìm.

## Con đường đã đi

![Hình 7. Vẫn những từ như ở truyện trước, nhưng là một câu hỏi khác.](figs/07-vi.svg)

Ở F, hòn đảo thứ hai mươi, có bánh ngọt, và Alice nâng cốc đọc mấy câu, vì thế nào cũng phải có người làm việc ấy:

::: {.verse}
**Nâng cốc ở bàn thứ hai mươi**

|     Bản đồ một mảnh, đếm xong
| Biết ngay có lối hay không qua cầu.
|     Đảo thì phải thử dài lâu,
| Rẽ sai một ngã từ đầu là thôi.
|     Có người chỉ lối đến nơi,
| Dò hai mươi chữ, đúng rồi, khen hay.
|     Chưa ai tìm thấy hôm nay,
| Cũng đừng nói chắc từ rày là không.
|     Cốc này mừng bạn gắng công,
| Và mừng áo khoác vẫn trông ta về.
:::

Từ F chỉ còn một cây cầu là đến A, và bốn chiếc áo khoác treo cả ở đó. Trong túi áo của mình, bà Brennisk thấy một tờ phiếu giao hàng. Mười một cây cầu mới cho khu mới đã về, đóng xong, sơn xong, và cây nào cũng có một đầu đỏ, một đầu trắng. Mỗi bến chỉ nhận một màu. Phải sơn các bến thế nào để cây cầu nào cũng lắp vừa?

## Bí mật toán học

> **Chu trình Hamilton** của một đồ thị là một chu trình chứa mọi đỉnh. **Đường đi Hamilton** là một đường đi đơn chứa mọi đỉnh.
>
> **Để nói "không".** Nếu đồ thị có chu trình Hamilton và ta bỏ đi $k$ đỉnh, với $k$ ít nhất là $1$, thì còn lại nhiều nhất $k$ mảnh. Vậy nếu còn hơn $k$ mảnh thì không có chu trình Hamilton. Còn nhiều nhất $k$ mảnh thì chưa chứng minh được gì.
>
> **Định lý Dirac.** Nếu đồ thị có $n\ge3$ đỉnh, và đỉnh nào cũng có ít nhất $\dfrac n2$ đỉnh kề, thì đồ thị có chu trình Hamilton. Điều kiện này đủ, nhưng không cần.

Cách đọc các ký hiệu: $n$ là số đỉnh, còn $k$ là số đỉnh ta bỏ đi cùng với các cạnh của chúng. Vạch ngang trong $\dfrac n2$ nghĩa là "chia cho". Nếu số đỉnh lẻ, chẳng hạn $n=7$, thì mỗi đỉnh cần ít nhất $3{,}5$ đỉnh kề, tức là bốn. Ở đây nhiều cây cầu giữa cùng hai đảo chỉ tính là một, vì ta đếm số đỉnh kề.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chu trình Hamilton | Hai mươi món rồi về lấy áo | Mỗi nơi đúng một lần |
| Khác câu hỏi của Euler | Cây cầu thứ ba nằm nghỉ | Để khỏi lẫn hai quy tắc |
| Nói "có" | Đưa ra danh sách chữ cái | Kiểm tra trong hai phút |
| Nói "không" | Bỏ hai bến, còn ba túp lều | Một lý do thay cho việc tìm rất lâu |
| Chưa ai biết cách nhanh | Thêm mười đảo, lâu gấp nghìn lần | Để biết vì sao tìm lâu đến thế |
| Dirac | Sáu dấu trong năm khoảng | Lời hứa khi có nhiều cầu |

## Thử nghĩ xem

1. Tám hòn đảo nằm như các đỉnh của một hình lập phương, và các cạnh của hình là cầu. Có vòng qua mọi đảo, mỗi đảo một lần, không? Lời hứa với $n/2$ có dùng được ở đây không?
2. Ba bến và bốn túp lều: mỗi lều có một cây cầu sang mỗi bến, ngoài ra không có cây nào khác. Có vòng qua mọi nơi, mỗi nơi một lần, không?
3. Vì sao trong lời hứa không thể thay $n/2$ bằng một số nhỏ hơn một chút? Hãy nhìn hai bến và ba túp lều.

::: {.answers}
**Lời giải.** 1. Có: đi ba cạnh của mặt đáy, lên trên, đi ba cạnh của mặt trên, rồi xuống. Lời hứa đòi bốn cây cầu ở mỗi đảo trong tám đảo, mà ở đây chỉ có ba, nên lời hứa không cho biết gì. 2. Không. Bỏ ba bến thì còn bốn mảnh. 3. Ở đó $n=5$, và nơi nào cũng có ít nhất hai cây cầu. Con số ấy chỉ kém $2{,}5$ một chút, thế mà đã không có vòng nào qua mọi nơi.
:::

## Ghi chú lịch sử

**Trò chơi gần như chẳng ai mua.** Năm 1857, William Rowan Hamilton giới thiệu một trò chơi tại cuộc họp của Hiệp hội Anh ở Dublin. Trò này chơi trên các cạnh của khối mười hai mặt, một khối có hai mươi đỉnh. Các đỉnh mang những chữ cái thay cho tên thành phố, và người chơi phải tìm một lộ trình ghé mỗi thành phố đúng một lần. Bản đồ trong truyện này chính là khối ấy ép phẳng ra. Một hãng làm bàn cờ mua trò chơi với giá 25 bảng, và năm 1859 trò chơi nhận bằng sáng chế ở London. Hãng chỉ bán được rất ít bộ.

*Nguồn: MacTutor, "Mathematical games and recreations"; W. W. Rouse Ball, Mathematical Recreations and Essays, Project Gutenberg 26839, phần về trò chơi Hamilton.*

**Một triệu đô la cho một phương pháp.** Có hay không một cách nhanh, bản đồ nào cũng dùng được, để tìm vòng như thế là câu hỏi thuộc về một trong bảy bài toán mà Viện Toán học Clay treo giải năm 2000. Bài toán ấy tên là "P và NP": điều gì kiểm tra được nhanh thì có tìm ra nhanh được không? Ai giải được sẽ nhận một triệu đô la. Còn định lý Dirac có từ năm 1952.

*Nguồn: Clay Mathematics Institute, "P vs NP"; G. A. Dirac, "Some Theorems on Abstract Graphs", Proceedings of the London Mathematical Society (3) 2 (1952), trang 69 đến 81.*
