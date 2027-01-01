---
title: Thấy mấy cái đầu?
form: 2
quote: "Tôi đợi ở đây từ hôm thứ ba. Phục vụ thì chậm, được cái không ai lấy mũ của tôi."
by: "Một cái giá treo áo, nếu biết nói"
---

Ba tối liền, chị thu ngân đã phục vụ một cái giá treo áo. Ai đó để nhầm vào hàng người, có cả mũ trên đầu, và vị khách ấy lịch sự quá, kiên nhẫn quá, nên chị chẳng nhận ra điều gì. Ô cửa của chị hẹp, hàng người đứng nối nhau thẳng ra xa, và chị chỉ thấy những cái đầu nhô cao hơn mọi cái đầu phía trước.

Trong hàng có bốn vị: Alice, Oliver, giáo sư Abel và cái giá treo áo. Cô bé Alice thấp nhất, rồi đến Oliver, rồi đến giáo sư, còn giá treo áo cao nhất. Cứ thấy một cái đầu thì chị thu ngân đặt lên bậu cửa một viên kẹo bạc hà.

![Hình 1. Hàng người gồm Alice, giáo sư, Oliver, giá treo áo, ô cửa ở bên trái. Thấy được ba cái đầu. Oliver bị giáo sư che mất.](figs/01-vi.svg)

Ô cửa có những quy tắc sau:

- Bốn vị cao thấp khác nhau đứng thành một hàng dọc. Vị đứng đầu thì lúc nào cũng thấy được.
- Mỗi vị phía sau chỉ thấy được nếu cao hơn tất cả các vị đứng trước mình.
- Trong $24$ tối sắp tới, bốn vị sẽ đứng theo mọi thứ tự có thể có, mỗi thứ tự đúng một lần.

Có $4\cdot3\cdot2\cdot1=24$ thứ tự, vì chỗ đầu có bốn cách chọn, chỗ thứ hai còn ba, chỗ thứ ba còn hai. Chị thu ngân muốn mua kẹo một lần cho cả $24$ tối. Chị cần bao nhiêu viên? Trung bình mỗi tối là mấy cái đầu? Một cái chén uống rượu, một cái ca, một hộp sữa và một hộp bánh cũng xếp thành hàng được trên bàn nhà bạn, miễn là bạn lùi ra vài bước mà nhìn dọc theo hàng. Trước hết hãy đoán đã.

## Số ở giữa

Oliver đoán, và cậu có lý do. Nếu giá treo áo đứng đầu thì chị chỉ thấy giá treo áo, tức là một cái đầu. Nếu bốn vị đứng từ thấp đến cao, Alice đứng đầu, thì chị thấy cả bốn. Số đầu đi từ $1$ đến $4$, nên trung bình nằm chính giữa, là $2\frac12$. Với $24$ tối thì cần $60$ viên kẹo.

Alice thử với ba vị, bỏ giá treo áo ra. Khi đó chỉ có sáu hàng người, và theo lý do của Oliver thì trung bình phải là $2$, nằm chính giữa $1$ và $3$.

![Hình 2. Tất cả sáu hàng người có ba vị, đầu hàng ở bên trái. Thanh đậm thì thấy được, thanh nhạt thì bị che. Số đầu là 3, 2, 2, 2, 1 và 1.](figs/02-vi.svg)

Cộng lại được $3+2+2+2+1+1=11$ cái đầu, chứ không phải $12$. Trung bình là $\frac{11}6$, kém hai một chút. Lý do của Oliver gãy ở chữ "nên". Nếu các số nằm cân đối quanh số ở giữa thì số ở giữa là trung bình. Nhưng có ai hứa điều ấy đâu, và ở đây cũng không phải thế: chỉ có một hàng thấy ba đầu, mà có đến hai hàng chỉ thấy một đầu.

## Hãy hỏi từng chỗ

Có thể viết ra hết $24$ hàng người. Làm thế thì chắc chắn, nhưng mất đứt một buổi tối. Với mười người thì sẽ là $3\,628\,800$ hàng, và chị thu ngân chắc không sống được đến lúc nhận kẹo.

Vì thế chị lấy một tờ bảng. Mỗi cột là một hàng người, và một nét gạch có nghĩa là: trong hàng người này, cái đầu ở chỗ này thấy được. Còn mỗi hàng của bảng là gì? Nếu là Alice thì cô đã chọn bốn vị khách. Chị thu ngân lấy bốn chỗ đứng, chỗ thứ nhất, thứ hai, thứ ba và thứ tư. Đây là tờ bảng của chị cho sáu hàng người có ba vị.

![Hình 3. Tờ bảng cho ba vị. Mỗi hàng của bảng là một chỗ đứng, mỗi cột là một hàng người của Hình 2. Cộng dọc được số đầu của từng hàng người, cộng ngang được 6, 3 và 2.](figs/03-vi.svg)

Cộng dọc là số đầu của từng tối, các số ấy lộn xộn. Cộng ngang thì được $6$, rồi $3$, rồi $2$. Đó là tất cả sáu hàng người, rồi một nửa, rồi một phần ba. Trông như có một quy luật, mà quy luật thì cần một lý do.

Ở chỗ thứ nhất, lúc nào cũng thấy được đầu. Với chỗ thứ ba, hãy cho ba vị đầu đi vòng tròn: ai đứng đầu thì xuống chỗ thứ ba, hai người kia tiến lên một chỗ. Sau ba bước như thế, ai cũng về chỗ cũ.

![Hình 4. Ba vị đầu đi vòng tròn, vị thứ tư đứng yên. Ai cũng đến chỗ thứ ba đúng một lần. Màu xanh là cái đầu thấy được ở chỗ ấy. Các chỗ khác không tô màu.](figs/04-vi.svg)

Trong ba hàng người ấy, ai cũng đứng ở chỗ thứ ba đúng một lần, với hai người kia ở phía trước. Vậy người cao nhất trong ba thì thấy được, còn không thì bị che. Trong ba hàng người có đúng một hàng có nét gạch ở chỗ thứ ba. Theo cách này, tất cả các hàng người chia thành từng nhóm ba hàng. Không hàng nào nằm trong hai nhóm, vì đi hết vòng thì lại về chỗ bắt đầu. Và mỗi nhóm góp đúng một nét gạch cho chỗ thứ ba.

Chỗ nào cũng làm được như vậy. Cho hai vị đầu đổi chỗ cho nhau thì chỗ thứ hai có một nét trong mỗi nhóm hai hàng người. Cho cả bốn vị đi vòng tròn thì chỗ thứ tư có một nét trong mỗi nhóm bốn hàng người. Ai đứng phía sau thì không quan trọng, vì người ấy không che ai ở phía trước.

| Chỗ đứng | Mấy hàng người thì có một nét | Số nét trong 24 hàng người |
|---|---:|---:|
| thứ nhất | 1 | 24 |
| thứ hai | 2 | 12 |
| thứ ba | 3 | 8 |
| thứ tư | 4 | 6 |
| tất cả | | 50 |

Chị cần $50$ viên kẹo. Trung bình mỗi tối là $\frac{50}{24}=\frac{25}{12}$ cái đầu, vào khoảng $2{,}08$. Chị chưa hề nhìn đến một hàng bốn vị nào.

Lấy bốn vị khách làm hàng của bảng thì cũng được việc. Alice chỉ thấy được khi đứng trước cả ba vị kia, tức là trong $6$ hàng người. Oliver phải đứng trước giáo sư và giá treo áo, nên được $8$. Giáo sư chỉ cần đứng trước giá treo áo, nên được $12$, còn giá treo áo thì thấy được trong cả $24$ hàng. Vẫn là bốn con số ấy.

::: {.verse}
**Cái giá treo áo**

| Tôi không chen lấn, không ho,
| Không hề hỏi giá, chẳng to tiếng gì.
| Mũ không ngả, miệng lầm lì,
| Ai ai cũng bảo: quý vì nết ngoan.
| Người chào, tôi chẳng hỏi han,
| Một chân đứng vững, an nhàn hơn hai.
:::

## Thôi thì vẽ ra hết

Mất mười viên kẹo mà không thấy chúng đi đâu thì Oliver không chịu. Thế là cậu vẽ ra hết $24$ hàng người.

![Hình 5. Hai mươi bốn hàng người có bốn vị, đầu hàng ở bên trái. Thanh đậm thì thấy được. Dưới mỗi hàng người là số đầu thấy được, số hai thì nằm trong ô đậm hơn.](figs/05-vi.svg)

Hình vẽ cho đúng con số của chị thu ngân. Sáu hàng người cho thấy một cái đầu, mười một hàng cho thấy hai, sáu hàng cho thấy ba, và một hàng cho thấy bốn. Vậy là $6+22+18+4=50$.

| Số đầu thấy được | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Số hàng người | 6 | 11 | 6 | 1 |
| Số viên kẹo | 6 | 22 | 18 | 4 |

![Hình 6. Tờ bảng của cả 24 hàng người. Các hàng người mang số từ 1 đến 24, theo thứ tự ở Hình 5, hết dòng này sang dòng khác. Cộng ngang được bốn tổng ngay ngắn, cộng dọc thì lộn xộn. Cách nào cũng ra 50.](figs/06-vi.svg)

Chưa ai từng thấy $\frac{25}{12}$ cái đầu trong một hàng người, và sẽ chẳng ai thấy. Trung bình là con số nói về tất cả các hàng người gộp lại. Nhờ số ấy chị biết phải mua bao nhiêu kẹo, chứ không biết ngày mai trên bậu cửa có mấy viên.

Bốn tổng ngang có cho biết bao nhiêu lần thấy đúng hai cái đầu không? Không, và với ba vị đã thấy được lý do. Cứ giữ nguyên các tổng $6$, $3$ và $2$, rồi dồn các nét gạch sang trái, nét nào vẫn ở hàng nấy.

![Hình 7. Hai tờ bảng có cùng các tổng ngang. Bên trái là các hàng người thật có ba vị, với ba cột có tổng bằng hai. Bên phải các nét gạch bị dồn sang trái, chỉ còn một cột có tổng bằng hai.](figs/07-vi.svg)

Ở bảng này, hai cái đầu xuất hiện ba lần, ở bảng kia chỉ một lần. Các tổng ngang thì giống hệt nhau. Vậy chúng quyết định trung bình, nhưng không quyết định mỗi số xuất hiện bao nhiêu lần. Muốn đếm mười một hàng người có đúng hai cái đầu thì cần một ý khác, hoặc cần tính kiên nhẫn của Oliver.

## Một hàng người dài hơn

Có người thứ năm đến thì bảng có thêm hàng thứ năm, và cứ mỗi nhóm năm hàng người lại có một nét ở đó. Như vậy trung bình tăng thêm $\frac15$. Cứ thế ta đi tiếp mà không phải vẽ gì cả.

| Số người trong hàng | 1 | 2 | 3 | 4 | 10 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| Số đầu trung bình | 1 | 1,5 | 1,83 | 2,08 | 2,93 | 5,19 |

![Hình 8. Số đầu trung bình với những hàng người dài đến một trăm người. Số ấy tăng càng lúc càng chậm.](figs/08-vi.svg)

Với một trăm người đứng trước cửa, trung bình chị thu ngân thấy chừng năm người. Con số này có dừng lại ở đâu không? Không bao giờ. Nếu hàng người dài gấp đôi, từ $n$ thành $2n$ người, thì bảng có thêm $n$ hàng mới, và mỗi hàng ấy góp thêm ít nhất $\frac1{2n}$. Tất cả góp thêm ít nhất một nửa. Nhưng phải biết đợi: muốn trung bình lên đến mười cái đầu thì cần $12\,367$ người đứng xếp hàng. (Các phân số ấy do máy tính cộng.)

Dấu hiệu của loại câu đố này là một trung bình hay một tổng lấy trên mọi trường hợp, khi có rất nhiều trường hợp và từng trường hợp thì lộn xộn. Lúc ấy ta chẻ thứ cần đếm thành các nét gạch, rồi cộng theo chiều mà chúng nằm ngay ngắn.

## Con đường đã đi

![Hình 9. Từ bậu cửa có kẹo bạc hà đến trung bình trên mọi hàng người.](figs/09-vi.svg)

Chị thu ngân mua năm mươi viên kẹo. Sau đó chị nói chuyện riêng với cái giá treo áo, và từ hôm ấy giá treo áo đứng giữ cửa. Còn trung bình thì chị ghi lên nhãn lọ kẹo.

::: {.verse}
**Nhãn lọ kẹo**

| Chỗ đầu, tính là một,
| Chỗ hai, một phần hai,
| Chỗ ba, một phần ba,
| Chỗ tư, chớ tính sai.
|
| Thêm một phần tư nữa,
| Cộng rồi hãy đi mua.
| Hàng người mà dài mãi
| Thì mấy kẹo cũng thua.
:::

Muốn có hàng người ngay ngắn thì cần cọc và dây, và trong sảnh lúc này có năm cây cọc. Giữa các cọc có thể mắc dây theo nhiều cách, nhưng có cách rất phiền: trong một vòng bốn cọc, đã có người đi quanh suốt hai tiếng. Người ta mắc được sáu sợi dây mà không có vòng nào như thế. Liệu còn chỗ cho sợi thứ bảy không?

## Bí mật toán học

> **Trung bình tính theo chỗ đứng.** Cho $n$ người cao thấp khác nhau đứng xếp hàng theo mọi thứ tự có thể có. Một người thấy được nếu cao hơn tất cả những người đứng trước mình. Khi đó số người thấy được trung bình là
>
> $$1+\frac12+\frac13+\dots+\frac1n.$$
>
> Lý do: trong $k$ người đầu hàng, ai cũng đứng ở chỗ thứ $k$ số lần như nhau, và cái đầu ở chỗ thứ $k$ thấy được đúng khi đó là người cao nhất trong $k$ người này. Vậy cái đầu ấy thấy được trong một phần $k$ của tất cả các thứ tự.
>
> **Quy tắc chung.** Trung bình của một tổng bằng tổng các trung bình. Điều này đúng cả khi các phần phụ thuộc lẫn nhau.

Trong câu chuyện, $n$ bằng $4$ và tổng là $1+\frac12+\frac13+\frac14=\frac{25}{12}$. Lấy số nét gạch của hàng thứ $k$ trong bảng chia cho số cột thì được trung bình của hàng ấy. Quy tắc chung chỉ nói rằng ta được phép cộng ngang trước. Trong ngôn ngữ của xác suất, trung bình ấy gọi là **kỳ vọng**, và quy tắc này gọi là tính tuyến tính của kỳ vọng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trung bình là số nét gạch chia cho số cột | Năm mươi viên kẹo cho 24 tối | Biến câu hỏi về trung bình thành một phép đếm |
| Cộng theo chỗ đứng | Bốn tổng ngang ngay ngắn | Khỏi phải kể ra mọi trường hợp |
| Đi vòng tròn | Ba vị đầu đi, vị thứ tư đứng yên | Thấy rằng cứ k lần thì có một lần thấy được |
| Số ở giữa không phải là trung bình | 11 cái đầu, không phải 12 | Nghi ngờ một lời đoán nhanh |
| Các tổng ngang không quyết định các cột | Nét gạch bị dồn sang trái | Biết phép đếm không cho ta điều gì |
| Thêm một người là thêm một hàng trong bảng | Mười cái đầu cho 12 367 người | Đi đến những hàng người dài mà không cần kể ra |

## Thử nghĩ xem

1. Uống trà xong, bốn vị lại đứng xếp hàng, theo thứ tự bất kỳ. Trung bình trên cả $24$ thứ tự, có mấy vị đứng đúng chỗ cũ của mình? Hãy nói rõ hàng, cột và nét gạch của bảng là gì.
2. Người ta mở thêm một ô cửa ở cuối hàng người. Có người đếm số đầu thấy được ở cả hai ô cửa rồi cộng lại. Trung bình được bao nhiêu?
3. Cứ chỗ nào có một vị cao đứng ngay trước một vị thấp hơn thì lại có tiếng càu nhàu. Trung bình trong một hàng bốn vị có mấy chỗ như thế?

::: {.answers}
**Lời giải.** 1. Mỗi hàng của bảng là một vị, mỗi cột là một thứ tự, và một nét gạch có nghĩa là vị này đứng đúng chỗ cũ của mình. Mỗi vị làm được thế trong $3\cdot2\cdot1=6$ thứ tự. Vậy có $4\cdot6=24$ nét cho $24$ thứ tự, và trung bình là $1$. Với bao nhiêu người thì trung bình cũng là $1$. 2. Nhìn từ phía sau thì các hàng người vẫn là đủ $24$ thứ tự. Vậy trung bình là $\frac{25}{12}+\frac{25}{12}=\frac{25}6$. Hai số ấy phụ thuộc lẫn nhau, nhưng điều đó không sao cả. 3. Có ba cặp chỗ đứng cạnh nhau. Cho hai vị ở đó đổi chỗ cho nhau thì trong hai thứ tự, đúng một thứ tự có tiếng càu nhàu. Vậy mỗi hàng của bảng có $12$ nét, và trung bình là $\frac{3\cdot12}{24}=1\frac12$.
:::

## Ghi chú lịch sử

**La Habana, ngày 10 tháng 7 năm 1987.** Bài đầu tiên của kỳ thi Olympic Toán quốc tế tổ chức ở Cuba nói về mọi thứ tự của các số từ $1$ đến $n$. Một số đứng đúng chỗ của mình gọi là điểm bất động, và $p_n(k)$ là số thứ tự có đúng $k$ điểm bất động. Phải chứng minh rằng $\sum_{k=0}^n k\cdot p_n(k)=n!$. Ở vế trái, các nét gạch được cộng theo cột, sau khi đã gom các cột có tổng bằng nhau. Cộng theo hàng thì có $n$ hàng, mỗi hàng $(n-1)!$ nét. Vậy câu hỏi đầu tiên ở trang này đã từng là câu hỏi đầu tiên của một kỳ thi Olympic.

*Nguồn: Olympic Toán quốc tế, [Đề thi IMO lần thứ 28, năm 1987](https://www.imo-official.org/assets/documents/problems/1987/1987_eng.pdf).*

**Một tổng không bao giờ dừng.** Pietro Mengoli học toán với Cavalieri ở Bologna, khi thầy mất thì được kế nhiệm ghế giáo sư. Năm 1650, cũng ở Bologna, ông xuất bản một cuốn sách về phép cộng các phân số. Trong sách ông chứng tỏ rằng tổng $1+\frac12+\frac13+\dots$ lớn vượt mọi số, tuy các số hạng gần số 0 bao nhiêu cũng được. Nếu đổi dấu xen kẽ, $1-\frac12+\frac13-\dots$, thì tổng hữu hạn, và ông cũng chứng minh được điều ấy.

*Nguồn: J. J. O'Connor và E. F. Robertson, [Pietro Mengoli](https://mathshistory.st-andrews.ac.uk/Biographies/Mengoli/), kho tư liệu lịch sử toán học MacTutor.*
