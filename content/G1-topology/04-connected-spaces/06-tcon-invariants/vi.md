---
title: Hộp chữ cái bị uốn cong
form: 2
quote: "Tôi có làm gì đâu. Tôi chỉ ngồi xuống thôi mà."
by: "Cây đàn piano, lời tự bào chữa"
---

Bác đánh xe bảo cây đàn piano thì hỏng mất ít nhiều, còn mấy chữ cái chẳng hề hấn gì. Bác mở hộp ra. Trong hộp có bảy mẩu dây thép, mẩu nào trông cũng như vừa bị một cây đàn ngồi lên ba ngày.

Bảy mẩu ấy vốn ghép thành chữ TOPOLIA, mỗi chữ cái một mẩu dây, để treo trên cổng cung điện. Bây giờ chẳng góc nào còn đúng chỗ, chẳng nét nào còn thẳng. Nhà vua hỏi mẩu nào là chữ T. Cậu bé Oliver cầm một mẩu xoay đi xoay lại. "Chắc là chữ L," cậu nói, "hoặc là con rắn." Bác đánh xe thề là không chỗ nào đứt, cũng không chỗ nào bị hàn dính vào nhau. Nhưng một chữ cái đã mất hết hình dạng thì còn gì mà đếm?

## Cái kẹp của nhà vua

![Hình 1. Bảy chữ cái sau chuyến đi. Không chữ nào bị cắt, không chữ nào bị hàn thêm, chỉ bị uốn cong.](figs/01-vi.svg)

Oliver định đem ra đo, nhưng vô ích. Dây đã cong thì góc khác, chiều cao cũng khác. Cô bé Alice thử đặt từng mẩu dây cạnh một trang sách in, và mẩu nào trông cũng hơi giống tất cả các chữ. Những gì mắt vẫn nhìn để nhận ra một chữ cái đều đã mất.

Nhà vua bèn cho hai bạn mượn cái kẹp gắp đường viên. Đó là cái kẹp rất tinh, dùng cho những viên đường rất nhỏ, và có thể gắp khỏi sợi dây đúng một điểm, không hơn. Alice lấy một mẩu dây và thử ở chỗ ba nhánh gặp nhau. Mẩu dây rời thành ba mảnh. Cô đặt điểm ấy lại chỗ cũ, rồi gắp một điểm ở giữa một nhánh: hai mảnh. Cô gắp điểm cuối cùng ở đầu một nhánh, và dây vẫn là một mảnh.

![Hình 2. Cùng một mẩu dây, vẽ ba lần. Số mảnh tùy vào chỗ bị gắp mất một điểm.](figs/02-vi.svg)

Uốn cong không làm những con số ấy thay đổi. Trước khi bị đàn ngồi lên, mẩu dây này có một chỗ mà hễ mất đi thì còn lại ba mảnh, và bây giờ cũng vẫn có. Việc uốn dây ghép mỗi chỗ của chữ cái cũ với đúng một chỗ trên mẩu dây cong, hai bên không chỗ nào thừa ra, không chỗ nào bị ghép hai lần. Việc ấy còn liên tục cả hai chiều, vì không có gì bị cắt và không có gì bị hàn. Một ánh xạ như thế gọi là **phép đồng phôi**. Cắt dây thì không phải phép đồng phôi: ở vết cắt, những chỗ vốn sát nhau bỗng xa nhau. Một điều giữ nguyên qua mọi phép đồng phôi gọi là một **bất biến**. Số mảnh là một bất biến, và con số mà cái kẹp tìm ra cũng vậy.

::: {.verse}
**Sau khi đàn ngồi lên**

| Ba ngày đàn đã ngồi lên,
| Chữ nào chữ nấy chẳng nên hình hài.
| Góc tan, cao thấp cũng phai,
| Đứng nằm chẳng rõ, ngắn dài chẳng hay.
| Gắp đi một điểm thử này,
| Đếm xem mấy mảnh: xưa nay vẫn vầy.
:::

## Vì sao các con số còn nguyên

Gọi $X$ là mẩu dây đã cong và $Y$ là chữ cái lúc ban đầu. Phép đồng phôi $h$ ghép mỗi chỗ của $X$ với đúng một chỗ của $Y$. Bây giờ ta bỏ chỗ $p$ khỏi $X$, và bỏ điểm tương ứng với $p$ là $h(p)$ khỏi $Y$. Những chỗ khác vẫn ghép đôi như cũ, và $h$ vẫn liên tục cả hai chiều. Vậy hai phần còn lại cũng đồng phôi với nhau. Mà phép đồng phôi đưa mảnh sang mảnh: ánh xạ liên tục đưa một thứ liền một mảnh sang một thứ liền một mảnh, và chiều về cũng thế. Vậy hai phần còn lại có số mảnh bằng nhau.

![Hình 3. Phép đồng phôi đưa chỗ p sang điểm tương ứng h(p), và đưa phần còn lại bên này sang phần còn lại bên kia.](figs/03-vi.svg)

Với điều này trong tay, Alice xét lần lượt các chữ cái của tấm biển.

| Chữ cái | Còn một mảnh | Còn hai mảnh | Còn ba mảnh |
|---|---|---|---|
| T | ở $3$ đầu mút | ở mọi chỗ khác | ở chỗ các nhánh gặp nhau |
| L, I | ở $2$ đầu mút | ở mọi chỗ khác | không có |
| O | ở mọi chỗ | không có | không có |
| P | trên vòng, và ở đầu mút của đuôi | ở phần còn lại của đuôi, và ở chỗ đuôi gặp vòng | không có |
| A | trên vòng, và ở $2$ bàn chân | ở phần còn lại của hai chân, và ở những chỗ chân gặp vòng | không có |

Vậy mẩu dây nào có chỗ cho ra số ba thì phải là chữ T. Hai mẩu gắp ở đâu cũng không rời ra là hai chữ O. Mẩu nào có đúng hai chỗ để lại một mảnh thì là L hoặc I. Còn lại P và A, đến đây thì cái kẹp bí. Gắp ở đâu trên hai chữ này cũng chỉ ra một hoặc hai mảnh, và cả hai chữ đều có vô số chỗ thuộc mỗi loại.

Nhưng ta hỏi thêm được nữa. Hãy gắp đi cùng một lúc **tất cả** những chỗ để lại hai mảnh. Phép đồng phôi đưa những chỗ ấy sang đúng những chỗ như thế ở bên kia, nên ở đây hai phần còn lại cũng phải khớp nhau. Chữ P còn lại cái vòng thiếu mất chỗ nối và điểm ở đầu mút của đuôi, tức là $2$ mảnh. Chữ A còn lại hai phần của cái vòng và hai bàn chân, tức là $4$ mảnh. Vậy hai chữ khác nhau. Bây giờ thì đọc được cái hộp rồi: các mẩu dây từ 1 đến 7 trong Hình 1 là O, T, A, rồi L hoặc I, rồi P, lại đến L hoặc I, và O.

![Hình 4. Chữ P và chữ A sau khi gắp đi tất cả những chỗ để lại hai mảnh. Những nét chấm đã bị gắp đi, và những chỗ nối, vẽ bằng vòng tròn trắng, cũng vậy. Chữ P còn hai mảnh, chữ A còn bốn.](figs/04-vi.svg)

Còn L và I? Có gắp mãi cũng không tìm ra chỗ khác nhau, vì hai chữ ấy không khác nhau. L là một chữ I bị bẻ gập, mà ở Topolia thì không ai nhìn thấy chỗ gập. Các con số bằng nhau không chứng minh được rằng hai thứ là một. Ở đây điều ấy được chứng minh bằng chính việc uốn dây.

## Sợi chỉ và khăn trải bàn

Khi các chữ cái đã nằm lại thành hàng, nhà vua có một câu hỏi lớn hơn. Ngài phải đánh số các chỗ trong xứ. Nếu xứ sở là một đường thẳng thì mỗi chỗ chỉ cần một con số, và những chỗ cạnh nhau có những con số gần nhau. Có cách nào vuốt thẳng mặt phẳng thành một đường thẳng không?

Đếm số điểm thì không thấy gì ngăn cản. Hình vuông có đúng bằng ấy điểm như đoạn thẳng. Mỗi chỗ trong hình vuông có hai con số, chẳng hạn $0{,}27$ và $0{,}83$. Ta trộn các chữ số xen kẽ nhau, $2$, $8$, $7$, $3$, và được một con số $0{,}2873$, từ đó đọc lại được cả hai số ban đầu. Nếu cẩn thận thì có thể biến cách này thành một phép ghép đôi chính xác. (Phải cẩn thận với những số viết được theo hai cách: $0{,}4999\ldots$ với vô số chữ số $9$ và $0{,}5$ là cùng một số.) Nhưng phép ghép ấy xé rách mọi thứ. Hai chỗ $(0{,}4999;0)$ và $(0{,}5;0)$ ở sát nhau, mà con số của chúng là $0{,}4090909$ và $0{,}5$.

Có phép ghép đôi nào tốt hơn, liên tục cả hai chiều không? Alice lấy sợi chỉ trong hộp kim chỉ và lấy tấm khăn trên bàn. Gắp một điểm khỏi sợi chỉ dài vô tận về cả hai phía. Sợi chỉ đứt làm hai, một bên là tất cả những gì ở phía trái, một bên là tất cả những gì ở phía phải. Bây giờ gắp một điểm khỏi tấm khăn rộng vô tận. Ta đi vòng qua cái lỗ, và tấm khăn vẫn liền một mảnh. Nếu $h$ là một phép đồng phôi từ đường thẳng sang mặt phẳng thì đường thẳng bỏ $p$ và mặt phẳng bỏ $h(p)$ phải có số mảnh bằng nhau. Nhưng số mảnh là $2$ và $1$. **Đường thẳng và mặt phẳng không đồng phôi với nhau.**

![Hình 5. Sợi chỉ thiếu một điểm thì đứt làm hai mảnh. Trên tấm khăn, ta đi vòng qua cái lỗ.](figs/05-vi.svg)

Hay là nhà vua bớt đòi hỏi đi? Giả sử ngài chỉ đánh số một mẩu vụn của xứ sở, một hình tròn bé tí. Ngài đòi hai điều: con số thay đổi mà không nhảy, và không có hai chỗ nào chung một số. Hình tròn liền một mảnh, nên các con số ấy lấp kín một khoảng số, không chừa chỗ trống. Bây giờ bỏ đi một chỗ mà con số nằm bên trong khoảng ấy, không ở đầu mút. Chỗ như thế có thật, vì hình tròn có vô số chỗ, mà nhiều nhất hai chỗ mang con số ở đầu mút. Hình tròn thiếu chỗ này vẫn liền một mảnh, nhưng các con số thì đã hở một chỗ ở giữa. Ánh xạ liên tục không thể làm thế với một thứ liền một mảnh. Vậy cách nào cho mỗi chỗ của mẩu vụn một con số thì cũng phải nhảy ở đâu đó, hoặc có số được dùng hai lần.

![Hình 6. Một mẩu vụn của tấm khăn và các con số của mẩu ấy. Hình tròn thiếu một chỗ vẫn liền một mảnh, khoảng số thiếu con số của chỗ ấy thì không.](figs/06-vi.svg)

Vì thế trên bản đồ, muốn láng giềng vẫn là láng giềng thì mỗi chỗ cần hai con số, và số nhà xếp dọc theo một đường thẳng thì không bao giờ giữ được mọi nhà hàng xóm ở gần nhau. Một thanh trượt cũng không lái được cây bút đến mọi chỗ trên tờ giấy, nếu ta muốn mỗi vị trí của thanh có một chỗ riêng, mỗi chỗ có một vị trí riêng, và không có cú nhảy nào ở cả hai chiều.

## Khi cái kẹp im lặng

Có khi hai thứ khác nhau mà cái kẹp không nhận ra. Một cái vòng và chữ Hy Lạp $\theta$, tức là cái vòng có một thanh ngang, đều vẫn liền một mảnh dù ta gắp điểm nào. Ở đây gắp hai điểm thì được. Cái vòng thiếu hai điểm lúc nào cũng còn hai mảnh. Trên chữ $\theta$, hãy gắp một điểm ở cung trên và một điểm ở cung dưới, thanh ngang vẫn giữ tất cả lại với nhau.

![Hình 7. Gắp hai điểm khỏi cái vòng thì còn hai mảnh. Gắp hai điểm khỏi chữ theta thì có thể vẫn còn một mảnh.](figs/07-vi.svg)

Mặt phẳng và không gian quanh ta là trường hợp khó hơn. Bỏ một điểm, cả hai vẫn liền một mảnh, bỏ hai điểm cũng thế, bỏ bao nhiêu điểm cũng thế, miễn là hữu hạn. Mặt phẳng và không gian không đồng phôi với nhau, nhưng muốn thấy điều đó thì phải đếm một thứ khác chứ không đếm mảnh: người ta xét những vòng dây chạy quanh cái lỗ, và hỏi có rút chúng lại thành một điểm được không. Đó là dụng cụ dành cho một cuốn sách sau.

| Cặp | Gắp đi những gì | Số mảnh còn lại | Rút ra điều gì |
|---|---|---|---|
| T và L | một điểm chọn khéo nhất | $3$ và nhiều nhất $2$ | khác nhau |
| P và A | mọi chỗ để lại hai mảnh | $2$ và $4$ | khác nhau |
| cái vòng và $\theta$ | hai điểm | luôn là $2$, và có khi $1$ | khác nhau |
| đường thẳng và mặt phẳng | một điểm | $2$ và $1$ | khác nhau |
| L và I | tùy ý | không thấy khác | chưa rút ra gì, nhưng uốn dây cho thấy: là một |
| mặt phẳng và không gian | hữu hạn điểm | $1$ và $1$ | không rút ra gì: phải dùng vòng dây |

Vậy phương pháp này chỉ đi được một chiều. Có một con số khác nhau thì xong chuyện: không cách uốn nào trên đời biến được thứ này thành thứ kia. Còn nếu mọi con số đều bằng nhau thì phép thử này không phân biệt được hai thứ, và ta chỉ biết có vậy.

## Con đường đã đi

![Hình 8. Từ những chữ cái cong đến mặt phẳng không phải là đường thẳng.](figs/08-vi.svg)

::: {.verse}
**Sợi chỉ và khăn trải bàn**

| Chỉ kia mất một điểm rồi,
| Bên này bên nọ đứt đôi hai đường.
| Khăn kia thủng lỗ cũng thường,
| Đi vòng một chút, bốn phương vẫn liền.
| Kéo căng, vò, uốn triền miên,
| Chỉ nào hóa vải cho phiền, đàn ơi.
:::

Chiều tối, tấm biển đã treo trên cổng. Các chữ vẫn còn cong queo, và nhà vua lấy làm ưng ý lắm. Chỉ có giáo sư Abel đứng nghiêng đầu ngắm mãi. Ông bảo rất có thể chữ L và chữ I đã đổi chỗ cho nhau, và tấm biển đang đọc là TOPOILA. Cả xứ không ai chứng minh được là ông nhầm. Bây giờ cái kẹp nằm trên bàn bếp, bên cạnh một ngọn nến, một sợi dây và một ấm trà. Ai muốn thử nào?

## Bí mật toán học

> **Bất biến.** Nếu $h:X\to Y$ là một phép đồng phôi và $p\in X$ thì $h$ thu hẹp thành một phép đồng phôi từ $X\setminus\{p\}$ sang $Y\setminus\{h(p)\}$. Vì vậy hai không gian này có số thành phần liên thông bằng nhau. Điều này vẫn đúng khi ta bỏ nhiều điểm của $X$ cùng những điểm tương ứng trong $Y$.
>
> **Định lý.** Đường thẳng $\mathbb R$ không đồng phôi với $\mathbb R^n$ với bất kỳ $n\ge2$ nào. Chính xác hơn: không tập con mở khác rỗng nào của $\mathbb R$ đồng phôi với một tập con mở của $\mathbb R^n$ với $n\ge2$.

Ký hiệu $X\setminus\{p\}$ đọc là "X bỏ p". $\mathbb R$ là đường thẳng, $\mathbb R^2$ là mặt phẳng. Trong $\mathbb R^n$ mỗi chỗ có $n$ con số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bất biến | Những gì cây đàn không làm thay đổi được | Chỉ ra hai thứ khác nhau |
| Bỏ một điểm rồi đếm | Cái kẹp của nhà vua | Phân biệt các chữ cái mà không cần nhìn hình dạng |
| Bỏ cả một loại chỗ | P còn $2$ mảnh, A còn $4$ | Dùng khi từng điểm riêng lẻ không giúp được |
| Đường thẳng khác mặt phẳng | Sợi chỉ và khăn trải bàn | Biết vì sao bản đồ cần hai con số, nếu muốn láng giềng vẫn là láng giềng |
| Số bằng nhau chưa chứng minh được "là một" | L và I, mặt phẳng và không gian | Biết khi nào phải tìm dụng cụ khác |

## Thử nghĩ xem

1. Dưới đáy hộp còn có một chữ Y, một chữ X và một dấu chấm than, tất cả bằng dây thép, và các nét gặp nhau ở đâu thì được hàn ở đó. Nếu được uốn tùy ý, thứ nào giống hệt một chữ cái của TOPOLIA?
2. Một đoạn thẳng có cả hai đầu mút, đoạn thứ hai chỉ có đầu mút bên trái. Hai đoạn có đồng phôi với nhau không?
3. Đường tròn có đồng phôi với mặt của quả bóng không?

::: {.answers}
**Lời giải.** 1. Chữ Y chính là chữ T: ba nhánh từ một chỗ. Chữ X thì mới, vì bỏ chỗ ở giữa thì còn $4$ mảnh. Dấu chấm than vốn đã gồm hai mảnh trước khi cái kẹp chạm vào, nên không giống chữ nào. 2. Không. Ở đoạn thứ nhất có hai chỗ để lại một mảnh, ở đoạn thứ hai chỉ có một. 3. Không. Hãy bỏ hai điểm ở mỗi bên. Đường tròn đứt thành hai mảnh. Trên quả bóng, ta đi vòng qua cả hai cái lỗ, và mặt bóng vẫn liền một mảnh.
:::

## Ghi chú lịch sử

**Tôi thấy mà không tin.** Tháng 1 năm 1874, trong một bức thư, Georg Cantor hỏi bạn mình là Richard Dedekind rằng có ghép đôi được các điểm của hình vuông với các điểm của một đoạn thẳng không. Ông viết rằng câu trả lời có vẻ hiển nhiên là "không", đến mức gần như chẳng cần chứng minh. Năm 1877 ông tìm ra câu trả lời là có. "Tôi thấy mà tôi không tin!" ông viết cho Dedekind. Phép ghép đôi của ông không liên tục, và chính ông đã nói rõ như vậy. Năm 1879 Eugen Netto chỉ ra rằng phép ghép đôi như thế không thể liên tục. Năm 1890 Giuseppe Peano tìm được một đường cong liên tục đi qua mọi điểm của hình vuông, và đường ấy buộc phải ghé một số điểm nhiều hơn một lần. Ai muốn vuốt thẳng mặt phẳng thì phải xé hoặc phải chồng lên nhau.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georg Cantor" và "Giuseppe Peano", MacTutor History of Mathematics Archive.*
