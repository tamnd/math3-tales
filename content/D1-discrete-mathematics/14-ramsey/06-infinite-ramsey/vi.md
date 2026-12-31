---
title: Rốt cuộc vẫn là trật tự
form: 2
quote: "Muốn lộn xộn cho hoàn hảo thì mất cả buổi chiều, mà cây nến nào cũng phải đặt thật đúng chỗ."
by: "Oliver, từ trên đầu thang"
---

Thứ Năm tuần thứ sáu, Oliver đứng trên thang suốt cả ngày, và đến tối thì cậu xếp lộn xộn được tám cây nến.

Tuần nào ở bàn ăn này cũng lòi ra một thứ trật tự gì đó, và cậu chán lắm rồi. Trên chiếc kệ dài phía trên tủ bát, các chân nến đứng cách đều nhau và được đánh số từ 1 trở đi. Cậu định cắm nến đỏ và nến xanh sao cho không ai tìm được trong hàng nến ấy chút gì đều đặn.

Giáo sư Abel hỏi thế nào thì gọi là đều đặn. Không nói rõ thì có cãi nhau đến nửa đêm cũng chưa xong. Hai người thống nhất chọn một thứ nhỏ mà rõ ràng, và trong truyện này chỉ thứ ấy mới tính là đều đặn. **Bộ ba cách đều** là ba cây nến cùng màu, trong đó cây ở giữa đứng đúng chính giữa hai cây kia. Chẳng hạn ba cây nến xanh ở các chỗ 2, 5 và 8 là một bộ ba cách đều, vì từ 2 đến 5 và từ 5 đến 8 đều là ba chỗ. Ba cây cùng màu đứng sát nhau cũng tính.

![Hình 1. Một bộ ba cách đều ở các chỗ 2, 5 và 8. Nến xanh có sọc, nến đỏ thì không.](figs/01-vi.svg)

Hàng nến có thể dài đến đâu mà vẫn không có bộ ba cách đều nào?

## Tám cây nến

Hàng nến của Oliver như sau: đỏ, đỏ, xanh, xanh, đỏ, đỏ, xanh, xanh. "Thế này thì đều như hoa văn trên thảm còn gì!" ông nha sĩ kêu lên, và ông nói đúng. Lần lượt mỗi màu hai cây cũng là một mẫu lặp. Oliver nhắc lại điều đã thống nhất. Chỉ bộ ba cách đều mới tính, mà cậu bảo hàng này không có bộ ba nào như thế. Alice kiểm tra theo cách ngắn nhất. Trong một bộ ba cách đều, biết cây đầu và cây giữa thì chỗ của cây thứ ba đã định sẵn. Nến đỏ ở các chỗ 1, 2, 5 và 6, nên có sáu cặp.

| Cây đầu và cây giữa | Cây thứ ba phải ở chỗ | Chỗ ấy có gì |
|---|---:|---|
| 1 và 2 | 3 | một cây nến xanh |
| 1 và 5 | 9 | không có gì |
| 1 và 6 | 11 | không có gì |
| 2 và 5 | 8 | một cây nến xanh |
| 2 và 6 | 10 | không có gì |
| 5 và 6 | 7 | một cây nến xanh |

Như thế là không có bộ ba cách đều màu đỏ. Nến xanh ở các chỗ 3, 4, 7 và 8, cây nào cũng đứng sau một cây nến đỏ hai chỗ. Với chúng, chỗ thứ ba lần lượt là 5, 11, 13, 10, 12 và 9, và không chỗ nào có nến xanh. Hàng tám cây như thế là được, và Oliver với tay lấy cây nến thứ chín.

![Hình 2. Hàng tám cây không có bộ ba cách đều nào. Ở chỗ 9, nến đỏ làm thành bộ ba với 1 và 5, còn nến xanh làm thành bộ ba với 7 và 8.](figs/02-vi.svg)

::: {.verse}
**Cây nến thứ chín**

| Hai cây nến đỏ mở hàng,
|     Hai xanh theo gót, lại sang đỏ rồi.
| Thêm hai xanh nữa là thôi,
|     Soát từng cặp một xong xuôi, nhẹ nhàng.
|
| Đến cây số chín, ngỡ ngàng:
|     Nếu xanh, bảy tám sẵn sàng kề bên.
| Đổi sang màu đỏ, chớ quên:
|     Cây năm, cây một đỏ trên kệ rồi.
:::

## Một hàng khác có hơn không?

Một cây nến thứ chín hỏng chỉ chứng tỏ rằng hàng này hỏng. Có $2^9=512$ hàng gồm chín cây nến, và ta có thể thử hết. Nhưng dùng lý lẽ thì ngắn hơn. Ta giả sử có một hàng chín cây không chứa bộ ba cách đều nào, rồi nhìn vào cây 4 và cây 6.

**Hai cây ấy cùng màu**, chẳng hạn màu đỏ. Cây 5 đứng chính giữa chúng, nên phải xanh. Cây 4 đứng chính giữa 2 và 6, nên cây 2 phải xanh. Cây 6 đứng chính giữa 4 và 8, nên cây 8 phải xanh. Thế là 2, 5 và 8 đều xanh, và đó chính là bộ ba cách đều ở Hình 1.

**Hai cây ấy khác màu.** Khi đó cây 5 cùng màu với một trong hai cây. Nếu cùng màu với cây 6 thì ta đọc hàng nến từ đầu bên kia. Khi ấy cây 9 thành cây 1, cây 6 thành cây 4, còn cây 5 vẫn ở giữa. Vì thế ta có thể coi như 4 và 5 cùng màu, chẳng hạn màu đỏ, còn 6 thì xanh. Từ đây trở đi không ai được chọn nữa.

| Hai cây này cùng màu | Nên cây này phải khác màu |
|---|---|
| 4 và 5, đỏ | cây 3 xanh |
| 3 và 6, xanh | cây 9 đỏ |
| 5 và 9, đỏ | cây 7 xanh |
| 6 và 7, xanh | cây 8 đỏ |
| 5 và 8, đỏ | cây 2 xanh |
| 2 và 3, xanh | cây 1 đỏ |

Bây giờ 1, 5 và 9 đều đỏ, và ta lại có một bộ ba cách đều. Tóm lại, chín cây nến với hai màu thì luôn chứa một bộ ba như thế. Hàng dài hơn cũng chẳng ích gì, vì chín cây đầu đã làm thành một hàng chín cây.

![Hình 3. Hai trường hợp của chín cây nến. Các cây mang số 0 là cho sẵn. Các số nhỏ khác cho biết thứ tự mà màu bị ép buộc, còn khung bao quanh bộ ba cách đều ở cuối.](figs/03-vi.svg)

Thêm màu thì có thoát được không? Hoặc nếu ta chỉ sợ mười cây nến cùng màu đứng cách đều nhau? **Định lý van der Waerden** trả lời là vẫn không thoát. Với mỗi số màu, và với mỗi số cây nến mà ta muốn thấy đứng cách đều, có một độ dài mà từ đó trở đi không hàng nến nào tránh được. Điều này ta tạm tin. Bạn có thể tìm chứng minh trong các sách về lý thuyết Ramsey.

## Danh sách không có người cuối

Oliver trèo xuống thang với một hy vọng cuối cùng. Từ trước đến nay, trật tự xuất hiện vì bữa tiệc đủ đông. Biết đâu khi bữa tiệc đông vô tận thì trật tự lại mất đi?

Đang cần thì có ngay một danh sách như vậy. Từ trưa, một danh sách khách mời cứ chui qua khe nhận thư, đánh số từ 1 trở đi, mãi không dừng. Bà chủ nhà nghĩ đến sáu chiếc ghế của mình.

Trong một danh sách vô tận như thế có ba người cùng một kiểu, có bốn người, có cả một triệu người, vì chỉ riêng phần đầu danh sách đã là một bữa tiệc đủ đông. Nhưng lần này ta đòi nhiều hơn: một **nhóm vô tận cùng một kiểu**, nghĩa là vô số khách đôi một quen nhau, hoặc vô số khách đôi một lạ nhau. Có nhóm đông bao nhiêu cũng được, chưa chắc đã có nhóm vô tận. Bạn hãy tưởng tượng khách thuộc về các câu lạc bộ, người cùng câu lạc bộ thì quen nhau, người khác câu lạc bộ thì lạ nhau. Khách 1 làm thành câu lạc bộ thứ nhất, khách 2 và 3 là câu lạc bộ thứ hai, khách 4, 5 và 6 là câu lạc bộ thứ ba, và câu lạc bộ sau đông hơn câu lạc bộ trước một người.

![Hình 4. Các câu lạc bộ có 1, 2, 3 người và đông dần lên. Trong mỗi câu lạc bộ ai cũng quen nhau, nhưng câu lạc bộ nào cũng có người cuối. Những người đứng đầu các câu lạc bộ thì lạ nhau.](figs/04-vi.svg)

Ở đây có những nhóm quen nhau đông bao nhiêu cũng được, nhưng nhóm nào cũng có người cuối. Dẫu vậy vẫn có một nhóm vô tận, nhưng là nhóm người lạ: ta lấy mỗi câu lạc bộ một người, chẳng hạn 1, 2, 4, 7, 11, v.v. Họ đôi một lạ nhau. Có phải lúc nào một trong hai kiểu cũng có một nhóm vô tận?

## Mỗi lần một vị khách

Alice cầm lấy đầu danh sách và làm như hôm thứ Năm tuần thứ hai. Cô chọn vị khách đầu tiên. Những người còn lại chia làm hai bên, bên quen và bên lạ với vị khách ấy. Nếu bên nào cũng có người cuối thì cả danh sách cũng có người cuối. Vì thế ít nhất một bên là vô tận. Đó là nguyên lý Dirichlet ở Chương 4, dùng cho vô số thứ xếp vào hai chỗ.

Alice giữ lại một bên vô tận và gạch bên kia đi. Sau tên vị khách, cô ghi một chữ cái cho biết đã giữ bên nào: Đ là bên quen, X là bên lạ. Rồi cô chọn vị khách đầu tiên trong số còn lại, và làm y như thế với phần sau. Lần nào phần còn lại cũng vô tận, nên không bao giờ hết khách để chọn.

Ta thử với một quy tắc mà ai cũng kiểm tra được. Hai vị khách quen nhau nếu số nhỏ là ước của số lớn, còn không thì họ lạ nhau.

| Chọn | Giữ bên | Chữ cái | Còn lại trong danh sách |
|---:|---|---|---|
| 1 | quen, tức là tất cả mọi người | Đ | 2, 3, 4, 5, 6, 7, v.v. |
| 2 | lạ | X | 3, 5, 7, 9, 11, 13, v.v. |
| 3 | lạ | X | 5, 7, 11, 13, 17, 19, v.v. |
| 5 | lạ | X | 7, 11, 13, 17, 19, 23, v.v. |

Ở vị khách 2, cả hai bên đều vô tận, và cô giữ bên kia cũng được. Còn sau vị khách 5, danh sách có còn vô tận không? Có. Chẳng hạn các số 31, 61, 91, v.v. vẫn ở lại. Các số này hơn một bội của $2\cdot3\cdot5=30$ đúng 1 đơn vị, nên không chia hết cho 2, cho 3 hay cho 5. Sau khách 7, ta cũng làm thế với các bội của $30\cdot7=210$, và ở mỗi bước sau cũng vậy.

![Hình 5. Bốn bước đầu tiên trên các số từ 1 đến 24. Vị khách được chọn nằm trong vòng tròn. Những người khác thì được giữ lại hoặc bị gạch đi.](figs/05-vi.svg)

Ghi chữ cái ấy để làm gì? Để một chữ cái nói thay cho mọi vị khách được chọn về sau, vì họ đều đến từ bên được giữ lại. Khách 3 có chữ X, nên ông lạ với khách 5, với khách 7 và với tất cả những ai được chọn sau ông. Lấy hai vị khách bất kỳ đã được chọn, chỉ cần xem chữ cái của người được chọn trước là biết màu của nét giữa họ.

Bây giờ ta có vô số chữ cái mà chỉ có hai loại. Một trong hai loại phải xuất hiện vô số lần, lại nhờ nguyên lý Dirichlet. Lấy tất cả các vị khách mang chữ cái ấy. Nét giữa hai người bất kỳ trong họ luôn cùng một màu, và nhóm này vô tận. Đó là **định lý Ramsey** cho danh sách vô tận, và ta đã không dùng đến điều gì riêng của quy tắc trong ví dụ.

Trong ví dụ của ta, chữ cái ấy là X, còn nhóm là 2, 3, 5, 7, 11, v.v. Đó là các số nguyên tố. Đến khách 2, mọi số chẵn lớn hơn bị gạch đi. Đến khách 3, mọi bội của 3 còn lại bị gạch đi, và các bước sau cũng thế. Vì vậy người được chọn tiếp theo luôn là số nhỏ nhất không có ước nào nhỏ hơn mình ngoài số 1. Không số nguyên tố nào là ước của một số nguyên tố khác, nên các vị khách này lạ nhau. Nếu lần nào Alice cũng giữ bên quen thì cô chọn được 1, 2, 4, 8, 16, v.v., và họ đôi một quen nhau. Như vậy danh sách này có nhóm vô tận của cả hai kiểu. Định lý thì chỉ hứa một trong hai.

![Hình 6. Các vị khách được chọn và chữ cái của họ. Mọi nét đi từ một vị khách sang bên phải đều có màu theo chữ cái của người ấy.](figs/06-vi.svg)

## Trang cuối của sổ khách

Định lý cho danh sách vô tận không nói bao nhiêu khách thì đủ để có năm người cùng một kiểu. Trong đó không có con số nào. Các buổi tối khác thì có, và bà chủ nhà ghi lại vào trang cuối của sổ khách.

| Tô hai màu cho | Luôn xuất hiện | Bao nhiêu là đủ |
|---|---|---|
| các nét giữa khách với nhau | một bộ ba cùng màu | 6 vị khách |
| các đĩa | $a$, $b$ và $a+b$ | 5 chiếc đĩa |
| các cây nến | một bộ ba cách đều | 9 cây nến |
| các nét của một danh sách vô tận | một nhóm vô tận cùng một kiểu | không có con số |

Ở mỗi dòng, có một thứ được tô hai màu, lộn xộn thế nào tùy ý, vậy mà vẫn sót lại một chút trật tự. Nhưng không phải trật tự nào cũng buộc phải có. Trong hàng đỏ, xanh, đỏ, xanh cứ luân phiên mãi, không bao giờ có hai cây cạnh nhau cùng màu, dù hàng dài đến đâu. Vì thế mỗi dòng trong bảng cần một chứng minh riêng. Oliver đọc trang giấy hai lần rồi đi thắp nến.

## Con đường đã đi

![Hình 7. Từ tám cây nến đến một danh sách không có người cuối.](figs/07-vi.svg)

Đó là bữa tối cuối cùng. Khách ra về, còn danh sách thì vẫn chui qua khe nhận thư. Chỉ còn lại gian bếp, với một ngăn kéo đầy nĩa và thìa, một chồng thẻ đánh số, và chưa ai sắp xếp gì ở đó cả. Với một ngăn kéo, liệu bạn có làm được điều mà Oliver không làm nổi với một chiếc thang?

## Bí mật toán học

> **Định nghĩa.** Trong toán học, "vô tận" gọi là "vô hạn". Một tập là **vô hạn** nếu lần lượt lấy ra từng phần tử thì không bao giờ hết.
>
> **Định lý (Ramsey, cho danh sách vô hạn).** Tô mỗi cặp số nguyên dương bằng một trong hai màu. Khi đó có một tập vô hạn $H$ gồm các số nguyên dương sao cho mọi cặp lấy từ $H$ đều cùng một màu.
>
> **Chứng minh.** Chọn số nhỏ nhất $v_1$. Các cặp $\{v_1,x\}$ có hai màu, nên các số $x$ chia làm hai phần. Có một phần là vô hạn. Giữ phần ấy lại, gọi màu của phần ấy là $c_1$, rồi chọn số nhỏ nhất $v_2$ trong đó. Cứ tiếp tục như vậy. Với $i<j$, cặp $\{v_i,v_j\}$ có màu $c_i$. Một trong hai màu xuất hiện vô số lần trong dãy $c_1,c_2,c_3,\dots$, và $H$ là tập tất cả các $v_i$ có màu ấy.
>
> **Định lý (van der Waerden, tạm tin).** Với mỗi số màu và mỗi số $k$ có một số $N$ sao cho tô các số $1,\dots,N$ kiểu gì cũng có $k$ số cùng màu và cách đều nhau. Với hai màu và $k=3$, số $N$ nhỏ nhất là 9.

Cách đọc các ký hiệu: $\{v_i,v_j\}$ là cặp gồm hai số ấy, không kể thứ tự. Số nhỏ $i$ cho biết $v_i$ được chọn ở bước $i$, còn $c_i$ là chữ cái mà Alice ghi sau tên người ấy. Các số cách đều nhau, chẳng hạn 2, 5, 8, làm thành một cấp số cộng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bộ ba cách đều | Các cây nến 2, 5 và 8 | Nói rõ thế nào là "đều đặn" |
| Hai cây định chỗ cây thứ ba | Cây 1 và cây 5 chỉ sang chỗ 9 | Kiểm tra một hàng nến chỉ bằng vài dòng |
| Đông bao nhiêu cũng được chưa phải là vô tận | Các câu lạc bộ đông dần, câu lạc bộ nào cũng có người cuối | Không lẫn hai điều với nhau |
| Mỗi vị khách một chữ cái | Đ hoặc X ghi sau tên | Một dấu nói thay cho mọi người đến sau |
| Nguyên lý Dirichlet hai lần | Trước là hai bên, sau là các chữ cái | Chứng minh định lý cho danh sách vô tận |

## Thử nghĩ xem

1. Trong hàng đỏ, xanh, xanh, đỏ, đỏ, xanh, xanh, đỏ có bộ ba cách đều nào không?
2. Hai vị khách trong danh sách vô tận quen nhau nếu tổng hai số của họ là số chẵn. Hãy tìm một nhóm vô tận đôi một quen nhau. Vì sao không có ba người nào đôi một lạ nhau?
3. Alice luôn phải giữ một bên vô tận. Với các câu lạc bộ ở Hình 4, nếu đến khách 2 mà cô giữ bên quen thì hỏng ở đâu?

::: {.answers}
**Lời giải.** 1. Không. Nến đỏ ở các chỗ 1, 4, 5 và 8. Các cặp 1 và 4, 1 và 5, 4 và 5 chỉ sang chỗ 7, 9 và 6, và ở đó không có nến đỏ. Các cặp còn lại chỉ ra ngoài hàng nến. Nến xanh ở các chỗ 2, 3, 6 và 7, và các cặp của chúng chỉ sang 4, 10, 12, 9, 11 và 8. 2. Tất cả các số chẵn, hoặc tất cả các số lẻ. Trong ba số luôn có hai số chẵn hoặc hai số lẻ, tổng của hai số ấy là số chẵn, nên hai người đó quen nhau. 3. Khách 2 chỉ quen khách 3. Khi ấy chỉ còn lại khách 3, và sau người này thì danh sách trống trơn.
:::

## Ghi chú lịch sử

**Một định lý mà tác giả không cần đến.** Frank Ramsey 25 tuổi khi bài báo "On a problem of formal logic" của ông được đọc trước Hội Toán học London, ngày 13 tháng 12 năm 1928. Ông muốn có một phương pháp cho biết một câu trong logic có thể đúng hay không, và trong lúc đi tìm, ông chứng minh định lý về các nhóm cùng một kiểu. Về sau người ta biết rằng trường hợp của ông có một chứng minh ngắn hơn, không cần định lý ấy, còn câu hỏi tổng quát thì không có phương pháp nào giải được. Ramsey mất ngày 19 tháng 1 năm 1930, sau một ca mổ, khi mới 26 tuổi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Frank Plumpton Ramsey", MacTutor History of Mathematics.*

**Ba người bên một tấm bảng.** Năm 1926, Bartel van der Waerden suy nghĩ về bài toán tô các số bằng hai màu, và ông nhờ hai đồng nghiệp giúp. Ông cùng Emil Artin và Otto Schreier vào phòng làm việc của Artin ở Đại học Hamburg. Họ vẽ lên bảng, và về sau ông kể lại rằng những ý nghĩ bất ngờ cứ vụt đến trong đầu. Một trong những ý ấy dẫn tới chứng minh. Ý ấy cũng cho thấy rằng với cách làm này không thể xét riêng hai màu. Phải chứng minh định lý cho mọi số màu cùng một lúc.

*Nguồn: R. L. Graham và J. H. Spencer, "Ramsey Theory", Scientific American, tháng 7 năm 1990, tr. 116.*
